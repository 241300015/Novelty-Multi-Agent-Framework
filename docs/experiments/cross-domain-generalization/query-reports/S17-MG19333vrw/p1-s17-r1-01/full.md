# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | XXxx年xx月xx日 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T08:04:28+00:00 |
| 材料所属时间 | 2026-11-30T07:45:49+00:00 至 2026-11-30T08:04:27+00:00 |
| 查新范围 | Transformer、注意力机制、高效Transformer、稀疏注意力机制、长序列、音乐生成、音乐结构、attention、efficient Transformer、sparse attention、long sequence、music generation、music structure |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

随着深度学习迅速发展，利用深度神经网络进行艺术的创作已经成为当今热门研究方向，自动创作音乐是其中的重要组成部分。最近几年，Transformer及其变体模型被越来越多地应用于音乐生成中，但这样做有两个普遍存在的挑战：首先，音乐的序列通常很长（超过10000个token），这使得二次复杂度的全注意力机制很难胜任；其次，音乐具有独特的重复结构，而现有方法并未针对这一特点进行建模，在生成具有很好结构的音乐方面有所欠缺。
本文研究针对音乐生成的长序列建模和音乐结构建模的方法，提出Museformer模型，这是一种结合细粒度和粗粒度注意力的 Transformer变体模型。具体来说，通过细粒度注意力机制，每个token直接关注到与音乐结构最相关的小节的所有token；通过粗粒度注意力机制，每个token只关注到其他小结的总结信息，而不是每一个具体的token，以减少计算成本。本文提出使用相似度统计的方法以探究音乐的结构，并据此结果来确定结构相关小节，同时利用区块稀疏等技术做到模型的高效编码实现。Museformer的优点为：一方面，细粒度注意力可以重点学习与音乐结构相关的信息，而粗粒度注意力可捕获其他上下文信息，两者结合使得模型具有良好的效果；另一方面，模型的效率较高，相较于原始Transformer，具有更低的存储和计算复杂度。
本文开展了全面的实验以探究Museformer的性能。客观和主观实验的结果证明Museformer相比其他模型在生成音乐上具有更高的质量和更好的结构，尤其是在长距离结构上具有明显优势。与全注意力模型相比，它可以建模超过3倍长的音乐序列，且具有更快的运行速度。

---

## 二、项目科学技术要点

- 提出结合细粒度与粗粒度注意力的 FC-Attention：对结构相关小节直接计算其全部 token 的注意力，对其他小节则仅关注其总结 token，以兼顾音乐重复结构建模与长序列计算开销控制。
- 提出基于音乐相似度统计分析重复结构并据此确定结构相关小节的方法，使细粒度注意力能够针对音乐中更可能重复的内容进行选择性关注。
- 针对音乐时序特点构造位置表示：以小节和节拍信息编码位置，并与 token 表示拼接后经线性层映射，替代仅依据 token 序列绝对位置的表示方式。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s17-r1-01 |
| 输入来源 | mineru |
| 页数 | 74 |
| 参考文献数量 | 85 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出结合细粒度与粗粒度注意力的 FC-Attention：对结构相关小节直接计算其全部 token 的注意力，对其他小节则仅关注其总结 token，以兼顾音乐重复结构建模与长序列计算开销控制。 | Proposes FC-Attention combining fine- and coarse-grained attention: tokens directly attend to all tokens in structure-related bars, while attending only to summary tokens of other bars, balancing music repetition-structure modeling and long-sequence computational cost. |
| NP-2 | 提出基于音乐相似度统计分析重复结构并据此确定结构相关小节的方法，使细粒度注意力能够针对音乐中更可能重复的内容进行选择性关注。 | Proposes analyzing repetition structures through music similarity statistics and using the results to determine structure-related bars, enabling fine-grained attention to selectively focus on content more likely to repeat. |
| NP-3 | 针对音乐时序特点构造位置表示：以小节和节拍信息编码位置，并与 token 表示拼接后经线性层映射，替代仅依据 token 序列绝对位置的表示方式。 | Constructs position representations for musical timing by encoding bar and beat information, concatenating them with token representations, and mapping them through a linear layer, instead of relying solely on absolute token-sequence positions. |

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
- 长序列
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
  - `(all:"music structure" OR all:"repetition structure") AND (all:"hierarchical attention" OR all:"multi-granularity attention" OR all:"coarse-to-fine attention")`（arxiv；零命中）
  - `(all:"local attention" OR all:"block sparse attention") AND (all:"landmark attention" OR all:"summary tokens" OR all:"pooled tokens")`（arxiv；有命中）
  - `(all:"long-range dependency" OR all:"global context") AND (all:"linear attention" OR all:"efficient attention" OR all:"sparse attention")`（arxiv；部分成功）
- **NP-2**
  - `(all:"music repetition" OR all:"repeated sections") AND (all:"similarity matrix" OR all:"self-similarity matrix" OR all:"music similarity")`（arxiv；有命中）
  - `(all:"music structure analysis" OR all:"music segmentation") AND (all:"self-similarity matrix" OR all:"recurrence plot" OR all:"novelty function")`（arxiv；有命中）
  - `(all:"music attention" OR all:"selective attention") AND (all:"repetition-aware" OR all:"structure-aware" OR all:"salience weighting")`（arxiv；有命中）
- **NP-3**
  - `(all:"bar embedding" OR all:"beat embedding") AND (all:"music language model" OR all:"symbolic music modeling")`（arxiv；零命中）
  - `(all:"concatenated embeddings" OR all:"linear projection") AND (all:"token embeddings" OR all:"position embeddings")`（arxiv；有命中）
  - `(all:"relative position encoding" OR all:"attention bias") AND (all:"bar position" OR all:"beat position")`（arxiv；零命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 19 张原始证据卡；Validator 通过 16 张，报告采用 16 张，拒绝 3 张。

### 6.2 相关文献

### card_99cf77cfe9101ff1ad8c22de · FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers

- 查新点：NP-1
- 主要贡献：提出面向长序列视频扩散 Transformer 的频域异构注意力框架 FreqFormer，按频带分别采用压缩低频内容上的稠密全局注意力、中频上的结构化块稀疏注意力和高频上的滑动窗口局部注意力，并通过频谱路由分配注意力头；还结合跨频带总结 token 交换信息及融合 GPU 执行方案。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：https://arxiv.org/pdf/2604.22808
    - 引文：Long-sequence video diffusion transformers hit a quadratic self-attention cost that dominates runtime and memory for very long token sequences. Most efficient attention methods use one approximation everywhere, yet video features are spectrally structured: low frequencies carry global layout and coarse motion; high frequencies carry texture and fine detail. We present FreqFormer, a frequency-aware heterogeneous attention framework. Token features are split into spectral bands with different operators: dense global attention on compressed low-frequency content, structured block-sparse attention on mid frequencies, and sliding-window local attention on high frequencies. A lightweight spectral routing network allocates heads across bands using layer statistics and the diffusion timestep,
    - 位置：artifact abs_173059e9d8b1260552406ecd chars:0-795
  - FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：https://arxiv.org/pdf/2604.22808
    - 引文：shifting compute toward global structure early in denoising and detail later. Cross-band summary tokens provide cheap residual exchange. FreqFormer is paired with a fused GPU execution plan that co-schedules dense, sparse, and local branches to cut kernel launches and memory traffic. We give a consistent complexity model, an orthonormal-decomposition view of approximation, and simulation-based systems numbers (throughput, arithmetic intensity, memory traffic, duration scaling). In simulations from 64K to 1M tokens, FreqFormer substantially reduces estimated attention FLOPs and KV-related memory traffic versus dense attention while keeping a hardware-friendly pattern, supporting spectrally structured heterogeneous attention as a practical direction for long-video diffusion transformers.
    - 位置：artifact abs_173059e9d8b1260552406ecd chars:796-1592

### card_c53924ee6fd012e70639652a · LiSA: Linear Stochastic Attention for Long-Range Visual Modeling

- 查新点：NP-1
- 主要贡献：提出 LiSA（Linear Stochastic Attention），一种线性注意力插件模块，通过基于截断随机游走的随机扩散过程实现高阶 token 交互，并采用自适应局部性偏向语义相近的邻居，以保留细粒度结构并实现稳定、高效训练。
- 相关性：0.83
- 置信度：0.96
- 来源：
  - LiSA: Linear Stochastic Attention for Long-Range Visual Modeling：https://arxiv.org/pdf/2611.04216
    - 引文：Self-attention has become the standard for modern sequence modeling, enabling Transformers to model long-range dependencies across a wide range of modalities. Despite these advances, its quadratic cost with respect to sequence length remains a significant computational bottleneck. Recent work addresses this limitation by introducing linear variants of self-attention, namely with kernel approximations of the softmax operator. However, their first-order aggregation restricts expressivity and struggles to capture higher-order structure. We propose Linear Stochastic Attention (LiSA), a linear attention plug-in module that enables higher-order token interactions via a stochastic diffusion process based on truncated random walks. LiSA incorporates adaptive locality, favoring semantically
    - 位置：artifact abs_fdffeff2cb940f83d64f029c chars:0-792
  - LiSA: Linear Stochastic Attention for Long-Range Visual Modeling：https://arxiv.org/pdf/2611.04216
    - 引文：similar neighbors to preserve fine-grained structures, while maintaining stable and efficient training. We conduct extensive experiments on classification, semantic segmentation, and object detection tasks and show improved results over state-of-the-art methods.
    - 位置：artifact abs_fdffeff2cb940f83d64f029c chars:793-1055

### card_4dceb0150a6a79cf55c16d67 · LayoutMamba: Efficient Document Layout Analysis with Hybrid Mamba-Transformer Networks

- 查新点：NP-1
- 主要贡献：提出用于文档版面分析的混合框架，结合稀疏注意力 Transformer 提取局部特征与 Mamba 状态空间机制建模长程依赖，并提出 Geometric Overlap Penalty Loss 以缓解版面对象重叠分布偏差。
- 相关性：0.72
- 置信度：0.97
- 来源：
  - LayoutMamba: Efficient Document Layout Analysis with Hybrid Mamba-Transformer Networks：https://arxiv.org/pdf/2610.34879
    - 引文：Document layout analysis (DLA) faces a long-standing dilemma: existing methods either capture rich local details at prohibitive computational cost (e.g., Transformer-based approaches with quadratic complexity) or achieve efficient global modeling but sacrifice fine-grained structural awareness (e.g., state-space models). This trade-off hinders deployment in resource-constrained scenarios. We present LayoutMamba, a hybrid framework that synergistically combines sparse-attention Transformers for localized feature extraction (O(n) complexity) and the recurrent state-space mechanism of Mamba for dilution-free long-range dependency modeling across the 2D document canvas. Our two-stage paradigm first uses a lightweight Transformer encoder to hierarchically distill salient local semantics;
    - 位置：artifact abs_1eaf8d9e1c3750ff5c2e3d9b chars:0-793
  - LayoutMamba: Efficient Document Layout Analysis with Hybrid Mamba-Transformer Networks：https://arxiv.org/pdf/2610.34879
    - 引文：second, Mamba propagates global contextual dependencies without attention dilution, enabling precise, efficient, and scalable layout understanding. We further identify a critical yet overlooked issue in existing DLA benchmarks: the inherent low-overlap distribution bias of layout objects, which we mitigate through a novel Geometric Overlap Penalty Loss (GOPLoss), a dual-optimization objective that minimizes redundant bounding box overlaps and encourages geometrically consistent predictions. Extensive experiments on PubLayNet and D4LA show that LayoutMamba surpasses state-of-the-art AP on PubLayNet with 8x fewer parameters and maintains leading performance on D4LA, ranking top-3 among published methods, achieving an unprecedented balance between accuracy, efficiency, and scalability. Our
    - 位置：artifact abs_1eaf8d9e1c3750ff5c2e3d9b chars:794-1591

### card_b65140b9f94d36658a05ef43 · BioBigBird: A Sparse Attention Model for Long-Range Dependency Processing in Biomedical Text

- 查新点：NP-1
- 主要贡献：提出面向生物医学文本的 BioBigBird 双向语言模型，采用稀疏注意力处理最长 4096 个 token 的序列，并结合多阶段预训练与多任务学习，以支持长程依赖建模及命名实体识别、关系抽取。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - BioBigBird: A Sparse Attention Model for Long-Range Dependency Processing in Biomedical Text：https://arxiv.org/pdf/2610.11430
    - 引文：While domain-specific Large Language Models (LLMs) have encoded vast biomedical knowledge, their limited context windows often hinder a deep understanding of nuanced relationships within and across texts. To address this limitation, we introduce BioBigBird, a bidirectional language model pre-trained on extensive biomedical literature and clinical data, specifically designed to handle long-range dependencies. BioBigBird leverages a sparse attention mechanism to process sequences up to 4096 tokens, and its training incorporates a multi-stage process to mitigate noise from the large-scale pre-training corpus. We further enhance its performance by employing a multi-task learning (MTL) framework that jointly optimizes for Named Entity Recognition and Relation Extraction. Comprehensive
    - 位置：artifact abs_b57a22c23ce7cfb9737ab813 chars:0-790
  - BioBigBird: A Sparse Attention Model for Long-Range Dependency Processing in Biomedical Text：https://arxiv.org/pdf/2610.11430
    - 引文：evaluations on the BLURB benchmark reveal that our MTL-enhanced BioBigBird achieves highly competitive results against state-of-the-art models. Our work contributes an effective methodology for developing powerful, long-context language models for specialized domains, demonstrating the value of extended sequence processing for complex text analysis. Our models are publicly available at https://huggingface.co/collections/bisectgroup/biobigbird.
    - 位置：artifact abs_b57a22c23ce7cfb9737ab813 chars:791-1238

### card_3e6d7409443940ae998ac0be · MS-GLA: Multi-Scale Gated Linear Attention for Addressing Representational Bottlenecks via Multi-Temporal Resolution

- 查新点：NP-1
- 主要贡献：提出多尺度门控线性注意力（MS-GLA），将注意力头分配到多个时间分辨率，并通过可学习的输入依赖融合层动态组合各组输出，以缓解单一时间分辨率下的表征瓶颈。
- 相关性：0.82
- 置信度：0.97
- 来源：
  - MS-GLA: Multi-Scale Gated Linear Attention for Addressing Representational Bottlenecks via Multi-Temporal Resolution：https://arxiv.org/pdf/2609.35664
    - 引文：Gated Linear Attention (GLA) Transformers advance linear recurrent models through data-dependent gating, but face a core limitation: the fixed-capacity memory matrices across all heads operate at a single temporal resolution, where each token is processed individually, forcing them to simultaneously encode local syntactic patterns and long-range semantic structure, creating a representational bottleneck that gating alone is insufficient to resolve. We introduce Multi-Scale Gated Linear Attention (MS-GLA), which addresses this by distributing attention heads across multiple temporal resolutions. Coarser resolutions pool longer token spans naturally specializing toward long-range dependencies, while finer head groups retain sensitivity to local syntactic structure. A learnable,
    - 位置：artifact abs_dc60502e0ac7b9cbda232d55 chars:0-786
  - MS-GLA: Multi-Scale Gated Linear Attention for Addressing Representational Bottlenecks via Multi-Temporal Resolution：https://arxiv.org/pdf/2609.35664
    - 引文：input-dependent fusion layer dynamically recombines head group outputs at each timestep, expanding effective memory capacity without increasing per-head state size. This multi-resolution decomposition draws on principles from Multi-Scale State-Space Models (MS-SSM), adapting them to the gated linear attention setting. We evaluate MS-GLA on language modeling, recall-intensive tasks, and long-context generalization. Across all settings, MS-GLA consistently achieves higher accuracy and lower perplexity than GLA at matched parameter counts, with up to 18.9% improvement on recall-intensive tasks and 9.5% lower average perplexity on language modeling benchmarks, validating multi-temporal resolution decomposition as a principled and effective extension of Gated Linear Attention.
    - 位置：artifact abs_dc60502e0ac7b9cbda232d55 chars:787-1569

### card_550fe4df3416e260c8fc41f7 · ADPTNet: Adaptive with Prescriptive Timescales Non-Linear SSM for Sequence Modelling

- 查新点：NP-1
- 主要贡献：提出 ADPTNet，通过结合线性注意力与黎曼优化构造局部拓扑共轭，并将其应用于静态全局动力学，以实现非线性且可预测的长期行为；论文还报告了其在多个序列任务上的表现及相关并行模拟扩展。
- 相关性：0.83
- 置信度：0.96
- 来源：
  - ADPTNet: Adaptive with Prescriptive Timescales Non-Linear SSM for Sequence Modelling：https://arxiv.org/pdf/2609.34034
    - 引文：A central aim of neuromorphic computing is to provide a viable alternative to highly energy-intensive Transformer-based AI. However, efficient alternatives struggle to capture the set of qualities that have secured the Transformer's status as the de facto standard in sequence modelling. Any realistic contender must be data-adaptive, able to capture long-range dependencies, and GPU-parallelisable, but also non-linearly recurrent to enable complex reasoning. Based on evidence suggesting the auditory cortex operates on fixed timescales, this work proposes the ADaptive with Prescriptive Timescales Network (ADPTNet) as a potential solution to achieving all four properties simultaneously. ADPTNet is built around local topological conjugates, obtained by a novel combination of linear attention
    - 位置：artifact abs_47889fb28d6b5a5b2deb6f22 chars:0-797
  - ADPTNet: Adaptive with Prescriptive Timescales Non-Linear SSM for Sequence Modelling：https://arxiv.org/pdf/2609.34034
    - 引文：and Riemannian optimisation, applied to static global dynamics. This enables non-linear yet predictable long-term behaviour. Dynamical systems theory proofs provide theoretical guarantees for the parametric control of ADPTNet's timescales (its Lyapunov spectrum). ADPTNet improves performance on Selective Copying over Hawk, the existing method balancing long-range memory and adaptability, while also improving state tracking over linear SSMs like Mamba. On sequential CIFAR-10, ADPTNet matches linear SSM accuracy and outperforms existing selective models (incl. the Transformer), using fewer parameters. We also introduce a neuromorphic SpikingADPTNet, which achieves a new state-of-the-art accuracy on the Spiking Speech Commands dataset ($83.56\%\pm0.15$). Finally, ADPTNet's constant
    - 位置：artifact abs_47889fb28d6b5a5b2deb6f22 chars:798-1587
  - ADPTNet: Adaptive with Prescriptive Timescales Non-Linear SSM for Sequence Modelling：https://arxiv.org/pdf/2609.34034
    - 引文：timescales enable two efficient, Jacobian-free extensions to the DEER parallel simulation algorithm (Conv and Forward DEER) that retain the same average convergence. Conv DEER adds no computational overhead beyond the network's forward pass and enables non-linear RNN parallelisation via iterated convolutions for the first time.
    - 位置：artifact abs_47889fb28d6b5a5b2deb6f22 chars:1588-1917

### card_75f025b0e5335317f2b00bfe · nnMNet: Baseline for Martian Terrain Semantic Segmentation

- 查新点：NP-1
- 主要贡献：提出用于火星地形语义分割的 nnMNet 基线，结合线性注意力以捕获全局上下文、轻量卷积以降低计算开销，并通过空间感知融合模块结合不同特征；同时整理并标准化三个数据集建立评测基准。
- 相关性：0.72
- 置信度：0.97
- 来源：
  - nnMNet: Baseline for Martian Terrain Semantic Segmentation：https://arxiv.org/pdf/2608.29609
    - 引文：Semantic segmentation is a crucial task for understanding Mars, the most Earth-like planet in our solar system. However, it is challenging because the Martian surface is highly unstructured and complex, making accurate pixel-level prediction and fine-grained annotation difficult. Recent advancements in deep learning have introduced numerous methods and datasets to address these challenges. Nevertheless, the field lacks a robust, publicly available, and reproducible baseline, as well as a unified benchmark to facilitate fair evaluations. In this work, we present nnMNet, a new baseline model designed for Martian terrain semantic segmentation. Building upon nnWNet, we integrate linear attention to better capture global context and employ lightweight convolutions to reduce computational
    - 位置：artifact abs_3e7c86c944e77759b3f88d7b chars:0-793
  - nnMNet: Baseline for Martian Terrain Semantic Segmentation：https://arxiv.org/pdf/2608.29609
    - 引文：overhead. To bridge the gap between local and global representations, we introduce the Spatially-Aware Fusion Block (SAFB), which augments and combines features with diverse characteristics. Furthermore, we establish a new benchmark by curating and standardizing three high-quality datasets for thorough evaluation. nnMNet achieves new state-of-the-art 86.61%, 83.25%, and 88.24% mIoU on SynMars-TW, SynMars-Air, and MarsScapes, respectively. Our code, models, and datasets are publicly available at https://github.com/dereklee0310/nnMNet.
    - 位置：artifact abs_3e7c86c944e77759b3f88d7b chars:794-1333

### card_a75f6923f851d15f74d3c1db · Self-Similarity-Based and Novelty-based loss for music structure analysis

- 查新点：NP-2
- 主要贡献：提出用于音乐结构边界检测的监督式方法，联合优化基于学习特征构建的自相似矩阵损失与基于该矩阵估计新颖度的损失，并通过自注意力学习相对于曲目上下文的特征。
- 相关性：0.78
- 置信度：0.98
- 来源：
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：Music Structure Analysis (MSA) is the task aiming at identifying musical segments that compose a music track and possibly label them based on their similarity. In this paper we propose a supervised approach for the task of music boundary detection. In our approach we simultaneously learn features and convolution kernels. For this we jointly optimize -- a loss based on the Self-Similarity-Matrix (SSM) obtained with the learned features, denoted by SSM-loss, and -- a loss based on the novelty score obtained applying the learned kernels to the estimated SSM, denoted by novelty-loss. We also demonstrate that relative feature learning, through self-attention, is beneficial for the task of MSA. Finally, we compare the performances of our approach to previously proposed approaches on the
    - 位置：artifact abs_80e98e78ca28852732d9a1ee chars:0-791
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：We propose to learn the kernels  \mathbf{K}^{\theta}  such that when convolved with the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  (see eq.(2)) along its main diagonal the resulting estimated novelty score  \mathbf{\hat{n}}_{i}^{\theta}  approximate a ground-truth novelty score  \mathbf{n}_{i} .<br>This kernel convolution can be simply implemented as an extra convolution layer (without bias) on top of the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  with a sigmoid output activation.<br>We then define the novelty-loss as
    - 位置：artifact parsed_5800cb5d9db8d8c3c6a30576 chars:12845-13370

### card_561e50389b85678eea76206e · SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss

- 查新点：NP-2
- 主要贡献：提出一种用于音乐结构分析的音频特征学习方法：训练深度编码器，使其生成的自相似矩阵逼近由标注结构构造的真实自相似矩阵，并以两者之间的损失进行训练。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：In this paper, we propose a new paradigm to learn audio features for Music Structure Analysis (MSA). We train a deep encoder to learn features such that the Self-Similarity-Matrix (SSM) resulting from those approximates a ground-truth SSM. This is done by minimizing a loss between both SSMs. Since this loss is differentiable w.r.t. its input features we can train the encoder in a straightforward way. We successfully demonstrate the use of this training paradigm using the Area Under the Curve ROC (AUC) on the RWC-Pop dataset.
    - 位置：artifact abs_0334f96d431e60a26bde8c7c chars:0-530
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：Generating a ground-truth SSM  \mathbf{S}_{ij} .<br>To generate  \mathbf{S}_{ij} , we rely on the homogeneity assumption, i.e. we suppose that all  t_{i}  that fall within an annotated segment are identical since they share the same label.<br>If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}=1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j})) .
    - 位置：artifact parsed_3a4ce6a5c3aa53caf9b31cf3 chars:7222-7687

### card_32423d9cde0c857bb3569784 · StructFormer: Document Structure-based Masked Attention and its Impact on Language Model Pre-Training

- 查新点：NP-2
- 主要贡献：研究通过构建结构感知文本语料并与纯文本语料对照进行预训练，实证考察全局注意力及文档结构对语言模型注意力模式和下游任务表现的影响。
- 相关性：0.28
- 置信度：0.98
- 来源：
  - StructFormer: Document Structure-based Masked Attention and its Impact on Language Model Pre-Training：https://arxiv.org/pdf/2411.16618
    - 引文：Most state-of-the-art techniques for Language Models (LMs) today rely on transformer-based architectures and their ubiquitous attention mechanism. However, the exponential growth in computational requirements with longer input sequences confines Transformers to handling short passages. Recent efforts have aimed to address this limitation by introducing selective attention mechanisms, notably local and global attention. While sparse attention mechanisms, akin to full attention in being Turing-complete, have been theoretically established, their practical impact on pre-training remains unexplored. This study focuses on empirically assessing the influence of global attention on BERT pre-training. The primary steps involve creating an extensive corpus of structure-aware text through arXiv
    - 位置：artifact abs_83ac2baf4c7df71ffab50143 chars:0-795
  - StructFormer: Document Structure-based Masked Attention and its Impact on Language Model Pre-Training：https://arxiv.org/pdf/2411.16618
    - 引文：data, alongside a text-only counterpart. We carry out pre-training on these two datasets, investigate shifts in attention patterns, and assess their implications for downstream tasks. Our analysis underscores the significance of incorporating document structure into LM models, demonstrating their capacity to excel in more abstract tasks, such as document understanding.
    - 位置：artifact abs_83ac2baf4c7df71ffab50143 chars:796-1167

### card_d628deeac373d6b9d0696c0c · Is Bottom-Up Attention Useful for Scene Recognition?

- 查新点：NP-2
- 主要贡献：研究将视觉显著性注意机制用于场景识别，比较显著性加权与剪枝，并提出分别处理显著和非显著区域、再通过多核学习组合的分类方法。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - Is Bottom-Up Attention Useful for Scene Recognition?：https://arxiv.org/pdf/1307.5702
    - 引文：The human visual system employs a selective attention mechanism to understand the visual world in an eficient manner. In this paper, we show how computational models of this mechanism can be exploited for the computer vision application of scene recognition. First, we consider saliency weighting and saliency pruning, and provide a comparison of the performance of different attention models in these approaches in terms of classification accuracy. Pruning can achieve a high degree of computational savings without significantly sacrificing classification accuracy. In saliency weighting, however, we found that classification performance does not improve. In addition, we present a new method to incorporate salient and non-salient regions for improved classification accuracy. We treat the
    - 位置：artifact abs_3dc1a9bd6048997bcfa68254 chars:0-793
  - Is Bottom-Up Attention Useful for Scene Recognition?：https://arxiv.org/pdf/1307.5702
    - 引文：salient and non-salient regions separately and combine them using Multiple Kernel Learning. We evaluate our approach using the UIUC sports dataset and find that with a small training size, our method improves upon the classification accuracy of the baseline bag of features approach.
    - 位置：artifact abs_3dc1a9bd6048997bcfa68254 chars:794-1077

### card_c143e07ae69dceb02ef806cb · The Impact of Positional Encodings on Multilingual Compression

- 查新点：NP-3
- 主要贡献：研究多语言压缩对位置编码的影响，指出在多语言语言模型中，正弦位置编码因其组合性和跨语言对齐特性而有优势；所给原文还报告，若干位置编码修改虽改善单语模型，却未提升多语言模型。
- 相关性：0.48
- 置信度：0.96
- 来源：
  - The Impact of Positional Encodings on Multilingual Compression：https://arxiv.org/pdf/2109.05388
    - 引文：In order to preserve word-order information in a non-autoregressive setting, transformer architectures tend to include positional knowledge, by (for instance) adding positional encodings to token embeddings. Several modifications have been proposed over the sinusoidal positional encodings used in the original transformer architecture; these include, for instance, separating position encodings and token embeddings, or directly modifying attention weights based on the distance between word pairs. We first show that surprisingly, while these modifications tend to improve monolingual language models, none of them result in better multilingual language models. We then answer why that is: Sinusoidal encodings were explicitly designed to facilitate compositionality by allowing linear projections
    - 位置：artifact abs_683e8368c2e2989ef75034c6 chars:0-799
  - The Impact of Positional Encodings on Multilingual Compression：https://arxiv.org/pdf/2109.05388
    - 引文：over arbitrary time steps. Higher variances in multilingual training distributions requires higher compression, in which case, compositionality becomes indispensable. Learned absolute positional encodings (e.g., in mBERT) tend to approximate sinusoidal embeddings in multilingual settings, but more complex positional encoding architectures lack the inductive bias to effectively learn compositionality and cross-lingual alignment. In other words, while sinusoidal positional encodings were originally designed for monolingual applications, they are particularly useful in multilingual language models.
    - 位置：artifact abs_683e8368c2e2989ef75034c6 chars:800-1402

### card_46e64744ceab942677bead2c · PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks

- 查新点：NP-3
- 主要贡献：提出面向多用户无线通信的 MAPS 多模态 token 传输方案，旨在 OFDM 信道和功率放大器非线性条件下实现节能传输，同时兼顾跨模态一致性、任务相关传输与 PAPR 降低。
- 相关性：0.20
- 置信度：0.98
- 来源：
  - PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks：https://arxiv.org/pdf/2609.08464
    - 引文：Task-oriented semantic communication (SemCom) empowered by multimodal large language models (MLLMs) has recently emerged as a promising paradigm for efficiently transmitting multimodal information, yet transmitting token embeddings over OFDM channels faces critical challenges due to hardware impairments, particularly the high peak-to-average power ratio (PAPR) that severely degrades energy efficiency under nonlinear power amplifiers. In this paper, we propose a novel PAPR-aware task-oriented multimodal token transmission framework. Specifically, we propose MAPS (Multimodal AI-driven PAPR-aware Token Transmission) scheme for energy-efficient multiuser wireless communications. The key challenge is to jointly ensure inter-modal consistency, task-relevant token transmission, and PAPR
    - 位置：artifact abs_1c237462a38bcc9fcb9ece0a chars:0-790
  - PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks：https://arxiv.org/pdf/2609.08464
    - 引文：reduction. To address this, we adopt a two-stage training strategy that integrates joint cross-modal alignment and PAPR reduction, followed by task-oriented fine-tuning. MAPS transmits multimodal token embeddings over an OFDM channel under a realistic Modified Rapp power amplifier. Specifically, we incorporate a trainable linear projection in the text branch for effective gradient propagation, design a balanced multimodal PAPR loss with variance-based equalization across users, and anchor the reconstruction loss to a fixed semantic target to preserve cross-modal alignment. Simulation results show that MAPS achieves balanced PAPR reduction across all modalities while maintaining strong inter-modal consistency. Under power amplifier nonlinearity, MAPS outperforms baseline schemes in both
    - 位置：artifact abs_1c237462a38bcc9fcb9ece0a chars:791-1587
  - PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks：https://arxiv.org/pdf/2609.08464
    - 引文：audio-visual question answering (AVQA) accuracy (64.5% gain) and task-oriented energy efficiency (64.4% gain) at an input back-off (IBO) of 3 dB, highlighting its effectiveness for energy-efficient multimodal semantic communication.
    - 位置：artifact abs_1c237462a38bcc9fcb9ece0a chars:1588-1820

### card_dd8ffe387df5c14568e21b7c · Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention

- 查新点：NP-3
- 主要贡献：提出 Energy-Gated Attention，通过学习得到的能量估计门控值聚合，并提出 Morlet Positional Encoding，以学习的高斯窗小波编码替代固定正弦位置编码；报告两者结合在 TinyShakespeare 上呈现互补的超加和效果。
- 相关性：0.55
- 置信度：0.97
- 来源：
  - Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：https://arxiv.org/pdf/2605.26355
    - 引文：Standard transformer attention computes pairwise token similarity but treats all tokens as equally salient and all positions as equally local, regardless of the informational structure of the input. We identify two complementary inductive biases that standard attention lacks: energy salience (which tokens concentrate informational energy, learned end-to-end without explicit frequency decomposition) and scale-selective locality (how far positional influence extends at each frequency, implemented via Morlet wavelet encoding). We address both with two simple components. Energy-Gated Attention (EGA) gates value aggregation by a learned energy estimate of key token embeddings, computed via a single linear projection; it selects what to attend to. Morlet Positional Encoding (MoPE) replaces
    - 位置：artifact abs_bcf6931c7aa79d4dbbc307c9 chars:0-794
  - Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：https://arxiv.org/pdf/2605.26355
    - 引文：fixed sinusoidal encodings with learned Gaussian-windowed wavelets that adapt the joint position-frequency localization to the corpus; it specifies where attention operates at each scale. On TinyShakespeare, EGA alone achieves +0.092 validation loss improvement over standard attention (+0.103 over Phase 1-3 baseline); MoPE alone is -0.032 (below baseline as a standalone encoding); but their combination achieves +0.119 -- more than the sum of parts. This superadditivity, observed across two independent training runs, is the central empirical finding: salience and locality are complementary inductive biases, each addressing a gap the other cannot fill alone. Ablations confirm that structured spectral priors (Morlet wavelet gates, scale-initialized heads, fixed sinusoidal PE) consistently
    - 位置：artifact abs_bcf6931c7aa79d4dbbc307c9 chars:795-1591
  - Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：https://arxiv.org/pdf/2605.26355
    - 引文：underperform their unconstrained learned counterparts, while complementary learned components interact superadditively. All experiments are at small scale (<=6M parameters, character-level benchmarks, single seed); larger-scale multi-seed validation is the most important direction for future work.
    - 位置：artifact abs_bcf6931c7aa79d4dbbc307c9 chars:1592-1890

### card_15c6daff45a65aed63b6ce2b · Energy-Gated Attention: Spectral Salience as an Inductive Bias for Transformer Attention

- 查新点：NP-3
- 主要贡献：提出 Energy-Gated Attention，通过键 token 嵌入的谱能量门控值聚合，使信息密集的 token 获得更大注意力；并报告其在 TinyShakespeare 和 Penn Treebank 上的实验结果及相关消融分析。
- 相关性：0.28
- 置信度：0.97
- 来源：
  - Energy-Gated Attention: Spectral Salience as an Inductive Bias for Transformer Attention：https://arxiv.org/pdf/2605.21842
    - 引文：Standard transformer attention computes pairwise similarity between queries and keys, treating all tokens as equally salient regardless of their intrinsic informational content. In turbulent fluid dynamics, coherent structures -- the energetically dominant, spatially organized patterns that persist amid background chaos -- carry a disproportionate fraction of total energy and govern all transport. We propose that tokens play an analogous role in transformer attention: informationally dense positions (morphological boundaries, syntactic heads, discourse markers) concentrate spectral energy and should attract proportionally more attention than background tokens (function words, repeated patterns, low-information filler). We propose Energy-Gated Attention (EGA): a simple modification that
    - 位置：artifact abs_9e35c5e581b2153969e561ca chars:0-796
  - Energy-Gated Attention: Spectral Salience as an Inductive Bias for Transformer Attention：https://arxiv.org/pdf/2605.21842
    - 引文：gates value aggregation by the spectral energy of key token embeddings, computed by a single learned linear projection that discovers the dominant spectral mode of the embedding field. On TinyShakespeare, EGA achieves +0.103 validation loss improvement with only 12,480 additional parameters (<0.26% overhead) and no measurable computational cost. The result is consistent on Penn Treebank (+0.101), demonstrating dataset independence. A systematic ablation across three wavelet families (fixed Morlet, Daubechies db2/db4, and a parametric Morlet) establishes that fixed structured bases are suboptimal -- the optimal energy direction is data-adaptive and non-sinusoidal -- while identifying learned wavelet packets as a promising open direction. The learned energy threshold converges to tau ~=
    - 位置：artifact abs_9e35c5e581b2153969e561ca chars:797-1592

### card_ac35e0aa6f6504bdf400e028 · PointTransformerX: Portable and Efficient 3D Point Cloud Processing without Sparse Algorithms

- 查新点：NP-3
- 主要贡献：提出 PointTransformerX，一种完全基于 PyTorch 的 3D 点云视觉 Transformer 主干网络，移除自定义 CUDA 算子和外部库，并引入 3D-GS-RoPE、线性投影式 patch embedding、推理时注意力窗口缩放及重新设计的前馈网络，以提升便携性和效率。
- 相关性：0.28
- 置信度：0.98
- 来源：
  - PointTransformerX: Portable and Efficient 3D Point Cloud Processing without Sparse Algorithms：https://arxiv.org/pdf/2604.24169
    - 引文：3D point cloud perception remains tightly coupled to custom CUDA operators for spatial operations, limiting portability and efficiency on non-NVIDIA, AMD, and embedded hardware. We introduce PointTransformerX (PTX), a fully PyTorch-native vision transformer backbone for 3D point clouds, removing all custom CUDA operators and external libraries while retaining competitive accuracy. PTX introduces 3D-GS-RoPE, a rotary positional embedding that encodes 3D spatial relationships directly in self-attention without neighborhood construction, and further replaces sparse convolutional patch embedding with a linear projection. PTX explores inference-time scaling of attention windows to improve accuracy without retraining. With a redesigned feed-forward network, PTX achieves 98.7\% of
    - 位置：artifact abs_2d6c59a7546c97368fd09bf4 chars:0-784
  - PointTransformerX: Portable and Efficient 3D Point Cloud Processing without Sparse Algorithms：https://arxiv.org/pdf/2604.24169
    - 引文：PointTransformer V3's accuracy on ScanNet with 79.2\% fewer parameters and executing 1.6\times faster while requiring just 253 MB memory. PTX runs natively on NVIDIA GPUs, AMD GPUs (ROCm), and CPUs, providing an efficient and portable foundation for point cloud perception.
    - 位置：artifact abs_2d6c59a7546c97368fd09bf4 chars:785-1058

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 4 | 有证据 |
| NP-3 | 5 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 5 |
| NP-3 | T-1 | completed | 6 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 19 | 19 | 37 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 19 |
| Validator 通过卡 | 16 |
| 最终 accepted 卡 | 16 |
| 拒绝记录 | 3 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_5c4754187d86b02f6751b268 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_9b4726fb664bc69ca5e7a543 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_0b93afa1bc5525b693bcfb58 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有保留卡片均为摘要层面的有限比较：涉及频带异构注意力、随机扩散、稀疏注意力、多时间分辨率或线性注意力等不同机制，但没有一张卡片确认或明确排除本查新点所需的关键组合——按结构相关小节与其他小节区分注意力范围、对前者直接访问全部 token、对后者仅访问总结 token，并由两种粒度分别处理相应信息。不同文献分别涉及注意力粒度、长程建模或总结 token，不能据此推定单篇文献披露了完整组合；摘要未提及也不构成已证实差异。因此目前不足以裁定该点的新颖性。 | semantic_evidence | 0 | 2 |
| NP-2 | insufficient_evidence | — | 现有卡片对相似度建模提供了有限依据：两篇音乐结构分析文献均以片段嵌入相似度构造自相似矩阵，用于音乐结构分析；但现有判断未确认其专门以相似度统计探究重复结构。更关键的是，所有卡片对“据此确定结构相关小节并供细粒度注意力直接关注”均为未知或材料不足。其余文献涉及文本结构或视觉显著性，不能据此补足该音乐机制。现有证据因此不足以判断目标主张的完整组合是否已有披露，也不足以据此作出新颖性裁定。 | semantic_evidence | 0 | 10 |
| NP-3 | insufficient_evidence | — | 现有保留卡片均未确认目标所述的音乐小节与节拍 embedding，也未确认将其与 token embedding 拼接后经线性层生成最终 token 表示。卡片涉及一般序列位置编码、注意力机制、多模态传输或三维空间位置编码，但其已审阅材料不足以判断目标的两项关键机制是否已由相关文献披露。因而既不能据此认定存在差异，也不能判断是否有单篇文献披露完整组合；多篇文献分别涉及位置编码或线性投影亦不足以证明完整组合的新颖性。 | semantic_evidence | 0 | 15 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_99cf77cfe9101ff1ad8c22de | completed | partially_usable | 已读摘要可确认 FreqFormer 按频率频带采用异构注意力：压缩低频内容使用稠密全局注意力，中频使用结构化块稀疏注意力，高频使用滑动窗口局部注意力，并提及跨频带总结 token 用于低成本残差交换。摘要未说明按结构相关小节划分 token、对相关小节内全部 token 进行注意力，或对其他小节仅关注总结 token；也未确认两种粒度分别处理结构相关信息与其他上下文的机制。 |
| card_c53924ee6fd012e70639652a | completed | partially_usable | 已读摘要可用于有限比较：LiSA 以截断随机游走的随机扩散实现高阶 token 交互，并通过自适应局部性偏向语义相近邻居，摘要也提及长序列效率与细粒度结构。但摘要未说明按结构相关小节与其他小节划分注意力、是否直接访问全部 token 或仅访问总结 token，也未确认两种粒度分别处理不同上下文；这些机制仍需正文核实。 |
| card_4dceb0150a6a79cf55c16d67 | completed | partially_usable | 已读摘要可用于有限比较：该文献描述了以稀疏注意力 Transformer 提取局部特征、以 Mamba 建模长程依赖的混合架构，并提及效率目标；但摘要未说明按结构相关小节与其他小节选择注意力粒度，也未说明小节总结 token 的使用方式。因此，具体注意力机制仍无法由已读材料确认。 |
| card_b65140b9f94d36658a05ef43 | completed | partially_usable | 已读摘要确认 BioBigBird 使用稀疏注意力处理最长 4096 个 token 的序列，并面向生物医学文本的长程依赖建模；但摘要未说明注意力如何按结构相关小节区分粒度，也未说明是否使用其他小节的总结 token。因此材料可用于比较其长序列注意力的总体定位，不能确认三个具体机制特征。 |
| card_3e6d7409443940ae998ac0be | completed | partially_usable | 已读摘要说明 MS-GLA 将注意力头分配到多个时间分辨率，较粗分辨率汇聚较长 token 片段以侧重长程依赖，较细分辨率保留对局部结构的敏感性，并以输入依赖融合层组合各组输出。这些内容可用于有限比较其多时间分辨率上下文处理机制；摘要未说明小节级结构关系、结构相关小节的全 token 注意力或其他小节的总结 token 注意力，故这些具体机制仍无法由已读材料确认。 |
| card_550fe4df3416e260c8fc41f7 | completed | partially_usable | 已读摘要可用于有限比较：确认 ADPTNet 以线性注意力与黎曼优化构造局部拓扑共轭，并结合静态全局动力学，且摘要提及长程依赖与计算效率相关目标。摘要未说明按结构相关小节选择注意力范围、对其他小节使用总结 token，或以两种注意力粒度分别处理信息；这些机制仍无法据此判断。 |
| card_75f025b0e5335317f2b00bfe | completed | partially_usable | 已读材料仅为 nnMNet 摘要，可确认该文献采用线性注意力捕获全局上下文，并以轻量卷积降低计算开销；摘要未说明按小节或结构相关性划分注意力，也未说明总结 token 的使用方式，因此只能用于有限的注意力与效率背景比较，不能确认三个特征的具体机制。 |
| card_a75f6923f851d15f74d3c1db | completed | partially_usable | 已读摘要及正文片段确认该文以学习得到的片段嵌入构造全曲自相似矩阵，并以标注片段标签形成的二值相似矩阵训练；另学习卷积核从自相似矩阵估计新颖度，用于音乐结构边界检测。材料足以比较相似性矩阵与结构分析的局部机制，但未见其统计重复结构并据此选定结构相关小节供细粒度注意力直接关注的机制；已读范围为部分正文，不能据此推断整篇文献均未披露。 |
| card_561e50389b85678eea76206e | completed | usable | 已读摘要及正文片段说明，SSM-Net训练深度编码器，使嵌入间余弦相似度构成的自相似矩阵逼近由标注片段标签生成的真实矩阵，并以矩阵损失训练；这可用于比较其相似关系建模与音乐结构分析机制。已读材料未说明利用相似度统计识别重复结构并据此选定小节供注意力关注；正文虽已读至评估和参考文献部分，但不能据此推断整篇文献不存在该机制。 |
| card_32423d9cde0c857bb3569784 | completed | partially_usable | 已读摘要确认该文研究结构感知文本与纯文本的语言模型预训练，并考察全局注意力、注意力模式及下游任务表现；可用于有限比较其文档结构与选择性注意力研究背景。摘要未说明音乐相似度统计、音乐重复结构识别，或据此确定小节并供细粒度注意力直接关注的机制；这些关系仍无法由已读材料判断。 |
| card_d628deeac373d6b9d0696c0c | completed | partially_usable | 已读摘要及正文片段说明该文研究视觉场景识别中的显著性加权、剪枝，以及将显著与非显著区域分别编码后用多核学习组合；可用于比较其选择性关注和区域处理机制。已读内容未涉及音乐相似度统计、音乐重复结构或按此确定小节并供细粒度注意力使用，且正文仅部分读取，不能据此推断整篇文献均未涉及。 |
| card_c143e07ae69dceb02ef806cb | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文讨论语言模型的位置表示，说明正弦位置编码、绝对位置编码及相对位置编码的机制，并分析位置表示的组合性；但已读材料未涉及音乐小节或节拍 embedding，也未确认将此类信息与 token embedding 拼接后经线性层生成最终表示。 |
| card_46e64744ceab942677bead2c | completed | partially_usable | 已读摘要及正文片段可用于有限比较：文献描述了多模态 token embedding、文本分支线性投影、非文本序列池化与全连接映射，以及接收端 token 拼接；这些内容支持判断其关注的是无线传输与跨模态对齐机制。已读部分未涉及音乐小节或节拍位置编码，也未说明将此类信息与 token embedding 拼接后映射；因此不能据此确认相关机制，也不能推断整篇文献没有披露。 |
| card_dd8ffe387df5c14568e21b7c | completed | usable | 已读摘要及方法正文片段确认该文提出以学习的 Morlet 小波编码替代固定正弦位置编码，并说明其位置表示及与注意力的结合方式；这些材料可用于比较一般 Transformer 位置编码机制。但已读内容未确认音乐小节或节拍 embedding，也未确认将此类信息与 token embedding 拼接后经线性层映射的机制，因此对这两项特征的比较仍有限。 |
| card_15c6daff45a65aed63b6ce2b | completed | partially_usable | 已读摘要及方法、实验部分可用于有限比较：该文明确描述以 token embedding 的线性投影估计谱能量，并据此门控注意力中的 value 聚合；还说明其因果约束及若干能量估计变体。已读材料未涉及音乐小节或节拍位置表示，也未描述将此类信息与 token embedding 拼接后映射为最终 token 表示；这些机制与该文所述注意力能量门控的关系不能据此确定。 |
| card_ac35e0aa6f6504bdf400e028 | completed | partially_usable | 已读摘要确认该文提出用于3D点云的3D-GS-RoPE，以在自注意力中编码3D空间关系，并以线性投影替代稀疏卷积式patch embedding；这些内容可用于有限比较其位置编码及投影设计。摘要未说明音乐小节或节拍嵌入，也未说明将位置嵌入与token嵌入拼接后映射为最终token表示，因此相关机制仍无法确认。 |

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
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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
| 1 | NP-3 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出结合细粒度与粗粒度注意力的 FC-Attention：对结构相关小节直接计算其全部 token 的注意力，对其他小节则仅关注其总结 token，以兼顾音乐重复结构建模与长序列计算开销控制。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片均为摘要层面的有限比较：涉及频带异构注意力、随机扩散、稀疏注意力、多时间分辨率或线性注意力等不同机制，但没有一张卡片确认或明确排除本查新点所需的关键组合——按结构相关小节与其他小节区分注意力范围、对前者直接访问全部 token、对后者仅访问总结 token，并由两种粒度分别处理相应信息。不同文献分别涉及注意力粒度、长程建模或总结 token，不能据此推定单篇文献披露了完整组合；摘要未提及也不构成已证实差异。因此目前不足以裁定该点的新颖性。  
**置信度：** 0.96  
**报告摘要：** 长序列建模文献已提出多种异构或稀疏注意力方案：FreqFormer按频带采用稠密、块稀疏和局部注意力，并以总结 token 进行跨频带信息交换；LiSA、BioBigBird、MS-GLA等则分别采用随机扩散、稀疏注意力或多时间分辨率处理长程依赖。它们与本查新点均涉及不同粒度或方式的上下文处理，但现有材料未能确认其按音乐结构相关小节与其他小节分组，并分别实施相关小节全 token 注意力和其他小节仅总结 token 注意力的完整组合。由于关键机制尚未核实，目前不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_cd1e6cebfa94d9ba1efcea55：已读摘要可确认 FreqFormer 按频率频带采用异构注意力：压缩低频内容使用稠密全局注意力，中频使用结构化块稀疏注意力，高频使用滑动窗口局部注意力，并提及跨频带总结 token 用于低成本残差交换。摘要未说明按结构相关小节划分 token、对相关小节内全部 token 进行注意力，或对其他小节仅关注总结 token；也未确认两种粒度分别处理结构相关信息与其他上下文的机制。
F1：摘要说明低频压缩内容采用稠密全局注意力，但未说明该内容对应结构相关小节，也未确认对这类小节的全部 token 直接计算注意力，故不足以判断该特征。
F2：摘要提及跨频带总结 token 用于低成本残差交换，但未说明 token 仅关注其他小节的总结 token、而非其全部 token；小节划分及注意力范围均未确认，故不足以判断。
F3：摘要确认按频带采用不同注意力操作，并提及总结 token 交换信息；但未确认这些操作分别处理结构相关信息与其他上下文，也未说明相应分组机制，故不足以判断。 (cards: card_99cf77cfe9101ff1ad8c22de)
  - wrk_6803314413a93a87e70dd6f2：已读摘要可用于有限比较：LiSA 以截断随机游走的随机扩散实现高阶 token 交互，并通过自适应局部性偏向语义相近邻居，摘要也提及长序列效率与细粒度结构。但摘要未说明按结构相关小节与其他小节划分注意力、是否直接访问全部 token 或仅访问总结 token，也未确认两种粒度分别处理不同上下文；这些机制仍需正文核实。
F1：摘要确认 LiSA 通过随机扩散和自适应局部性进行高阶 token 交互，但未说明 token 是否直接关注结构相关小节的全部 token，故该特征无法判断。
F2：摘要提及自适应局部性偏向语义相近邻居，却未说明是否以其他小节的总结 token 作为注意对象，也未说明是否排除其全部 token，故该特征无法判断。
F3：摘要描述随机扩散、自适应局部性及细粒度结构保留，但未确认两种注意力粒度分别处理结构相关信息与其他上下文信息，故该特征无法判断。 (cards: card_c53924ee6fd012e70639652a)
  - wrk_b97bd2bb9796233a3a820753：已读摘要可用于有限比较：该文献描述了以稀疏注意力 Transformer 提取局部特征、以 Mamba 建模长程依赖的混合架构，并提及效率目标；但摘要未说明按结构相关小节与其他小节选择注意力粒度，也未说明小节总结 token 的使用方式。因此，具体注意力机制仍无法由已读材料确认。
F1：摘要说明稀疏注意力 Transformer 用于局部特征提取，但未说明 token 是否直接关注结构相关小节的全部 token，故该特征的关键机制无法确认。
F2：摘要提及局部特征提取与 Mamba 的全局上下文建模，但未说明其他小节是否以总结 token 作为注意力对象，故无法确认该机制。
F3：摘要确认该文献结合稀疏注意力 Transformer 与 Mamba 分别处理局部特征和长程依赖，但没有说明两种注意力粒度如何按结构相关信息与其他上下文信息分配，故无法确认该特征。 (cards: card_4dceb0150a6a79cf55c16d67)
  - wrk_b12f3aedd45a261b991da096：已读摘要确认 BioBigBird 使用稀疏注意力处理最长 4096 个 token 的序列，并面向生物医学文本的长程依赖建模；但摘要未说明注意力如何按结构相关小节区分粒度，也未说明是否使用其他小节的总结 token。因此材料可用于比较其长序列注意力的总体定位，不能确认三个具体机制特征。
F1：摘要仅确认 BioBigBird 采用稀疏注意力处理长序列，未说明 token 是否直接关注结构相关小节的全部 token，故该机制及必要条件无法确认。
F2：摘要未说明是否以其他小节的总结 token 作为粗粒度注意力对象，也未说明其是否替代对全部 token 的关注，故无法确认该特征。
F3：摘要只概述稀疏注意力及长程依赖用途，未披露两种注意力粒度分别处理结构相关信息与其他上下文信息的机制，故无法判断该特征。 (cards: card_b65140b9f94d36658a05ef43)
  - wrk_e6997d11b7c916abadf028e2：已读摘要说明 MS-GLA 将注意力头分配到多个时间分辨率，较粗分辨率汇聚较长 token 片段以侧重长程依赖，较细分辨率保留对局部结构的敏感性，并以输入依赖融合层组合各组输出。这些内容可用于有限比较其多时间分辨率上下文处理机制；摘要未说明小节级结构关系、结构相关小节的全 token 注意力或其他小节的总结 token 注意力，故这些具体机制仍无法由已读材料确认。
F1：摘要确认较细分辨率的注意力头保留对局部句法结构的敏感性，但未说明 token 是否直接关注结构相关小节的全部 token，也未确认小节级结构条件；因此该特征的关键机制不足以判断。
F2：摘要提到较粗分辨率会汇聚较长 token 片段并侧重长程依赖，但未说明这些片段是其他小节的总结 token，或 token 仅关注总结 token 而非该小节全部 token；所需机制无法确认。
F3：摘要确认不同时间分辨率分别偏向长程依赖与局部句法结构，并由融合层组合输出；但未说明其按结构相关信息与其他上下文信息分工，也未确认小节级结构关系，故不足以判断该特征。 (cards: card_3e6d7409443940ae998ac0be)
  - wrk_f157b4e7332cd4058bd4a5b5：已读摘要可用于有限比较：确认 ADPTNet 以线性注意力与黎曼优化构造局部拓扑共轭，并结合静态全局动力学，且摘要提及长程依赖与计算效率相关目标。摘要未说明按结构相关小节选择注意力范围、对其他小节使用总结 token，或以两种注意力粒度分别处理信息；这些机制仍无法据此判断。
F1：摘要确认该文采用线性注意力并关注长程依赖，但未说明 token 是否直接关注结构相关小节的全部 token，也未交代按小节结构选择注意范围，故不足以判断该机制。
F2：摘要提及线性注意力及长程行为，但未说明以其他小节的总结 token 作为上下文，也未说明其取代对全部 token 的关注，故不足以判断。
F3：摘要确认 ADPTNet 结合线性注意力与其他动力学构造，但未披露两种注意力粒度分别处理结构相关信息与其他上下文信息，故不足以判断该特征。 (cards: card_550fe4df3416e260c8fc41f7)
  - wrk_c55b9ad11e7321c9f7421f4a：已读材料仅为 nnMNet 摘要，可确认该文献采用线性注意力捕获全局上下文，并以轻量卷积降低计算开销；摘要未说明按小节或结构相关性划分注意力，也未说明总结 token 的使用方式，因此只能用于有限的注意力与效率背景比较，不能确认三个特征的具体机制。
F1：摘要确认 nnMNet 使用线性注意力捕获全局上下文，但未说明 token 是否直接关注结构相关小节的全部 token，相关机制及条件无法判断。
F2：摘要提及线性注意力和降低计算开销，但未说明是否以其他小节的总结 token 作为粗粒度注意力对象，故无法确认该机制。
F3：摘要只说明线性注意力用于捕获全局上下文，没有披露两种注意力粒度分别处理结构相关信息与其他上下文信息，无法判断该特征。 (cards: card_75f025b0e5335317f2b00bfe)

**原文核验证据：**
  - rev_ev_c622ae04158a1718b4db670f · wrk_b12f3aedd45a261b991da096 · abs_b57a22c23ce7cfb9737ab813 [0, 1238): While domain-specific Large Language Models (LLMs) have encoded vast biomedical knowledge, their limited context windows often hinder a deep understanding of nuanced relationships within and across texts. To address this limitation, we introduce BioBigBird, a bidirectional language model pre-trained on extensive biomedical literature and clinical data, specifically designed to handle long-range dependencies. BioBigBird leverages a sparse attention mechanism to process sequences up to 4096 tokens, and its training incorporates a multi-stage process to mitigate noise from the large-scale pre-training corpus. We further enhance its performance by employing a multi-task learning (MTL) framework that jointly optimizes for Named Entity Recognition and Relation Extraction. Comprehensive evaluations on the BLURB benchmark reveal that our MTL-enhanced BioBigBird achieves highly competitive results against state-of-the-art models. Our work contributes an effective methodology for developing powerful, long-context language models for specialized domains, demonstrating the value of extended sequence processing for complex text analysis. Our models are publicly available at https://huggingface.co/collections/bisectgroup/biobigbird.
  - rev_ev_043c648ec88b721b614cf924 · wrk_f157b4e7332cd4058bd4a5b5 · abs_47889fb28d6b5a5b2deb6f22 [0, 1917): A central aim of neuromorphic computing is to provide a viable alternative to highly energy-intensive Transformer-based AI. However, efficient alternatives struggle to capture the set of qualities that have secured the Transformer's status as the de facto standard in sequence modelling. Any realistic contender must be data-adaptive, able to capture long-range dependencies, and GPU-parallelisable, but also non-linearly recurrent to enable complex reasoning. Based on evidence suggesting the auditory cortex operates on fixed timescales, this work proposes the ADaptive with Prescriptive Timescales Network (ADPTNet) as a potential solution to achieving all four properties simultaneously. ADPTNet is built around local topological conjugates, obtained by a novel combination of linear attention and Riemannian optimisation, applied to static global dynamics. This enables non-linear yet predictable long-term behaviour. Dynamical systems theory proofs provide theoretical guarantees for the parametric control of ADPTNet's timescales (its Lyapunov spectrum). ADPTNet improves performance on Selective Copying over Hawk, the existing method balancing long-range memory and adaptability, while also improving state tracking over linear SSMs like Mamba. On sequential CIFAR-10, ADPTNet matches linear SSM accuracy and outperforms existing selective models (incl. the Transformer), using fewer parameters. We also introduce a neuromorphic SpikingADPTNet, which achieves a new state-of-the-art accuracy on the Spiking Speech Commands dataset ($83.56\%\pm0.15$). Finally, ADPTNet's constant timescales enable two efficient, Jacobian-free extensions to the DEER parallel simulation algorithm (Conv and Forward DEER) that retain the same average convergence. Conv DEER adds no computational overhead beyond the network's forward pass and enables non-linear RNN parallelisation via iterated convolutions for the first time.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出基于音乐相似度统计分析重复结构并据此确定结构相关小节的方法，使细粒度注意力能够针对音乐中更可能重复的内容进行选择性关注。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片对相似度建模提供了有限依据：两篇音乐结构分析文献均以片段嵌入相似度构造自相似矩阵，用于音乐结构分析；但现有判断未确认其专门以相似度统计探究重复结构。更关键的是，所有卡片对“据此确定结构相关小节并供细粒度注意力直接关注”均为未知或材料不足。其余文献涉及文本结构或视觉显著性，不能据此补足该音乐机制。现有证据因此不足以判断目标主张的完整组合是否已有披露，也不足以据此作出新颖性裁定。  
**置信度：** 0.94  
**报告摘要：** Self-Similarity-Based and Novelty-based loss for music structure analysis与SSM-Net均利用片段嵌入相似度构造自相似矩阵，用于音乐结构分析；前者还据此估计新颖度并检测结构边界。这些工作与本查新点在音乐相似关系建模方面有交集，但现有材料未确认其专门以相似度统计分析重复结构，也未确认据此选定结构相关小节并供细粒度注意力直接关注。其他候选文献涉及文档结构或视觉显著性，不能补足这一机制。完整技术组合是否已有披露尚不明确，因此目前不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_40ef221ac0c08df93ce1d524：已读摘要及正文片段确认该文以学习得到的片段嵌入构造全曲自相似矩阵，并以标注片段标签形成的二值相似矩阵训练；另学习卷积核从自相似矩阵估计新颖度，用于音乐结构边界检测。材料足以比较相似性矩阵与结构分析的局部机制，但未见其统计重复结构并据此选定结构相关小节供细粒度注意力直接关注的机制；已读范围为部分正文，不能据此推断整篇文献均未披露。
F1：正文说明以片段嵌入间的相似度构造全曲自相似矩阵，并用标注片段标签生成的二值矩阵监督其学习，确认了利用相似性关系分析音乐结构的一部分机制；但该矩阵主要用于边界检测及新颖度估计，未确认其专门统计或探究重复结构的机制。
F2：已读正文描述从自相似矩阵估计新颖度并据此检测结构边界，也描述编码器中的自注意力用于相对特征学习；但未确认依据相似度统计选定结构相关小节并将其直接提供给细粒度注意力，现有材料不足以判断该特征。 (cards: card_a75f6923f851d15f74d3c1db)
  - wrk_cce8f9e40216e66f5f8ac772：已读摘要及正文片段说明，SSM-Net训练深度编码器，使嵌入间余弦相似度构成的自相似矩阵逼近由标注片段标签生成的真实矩阵，并以矩阵损失训练；这可用于比较其相似关系建模与音乐结构分析机制。已读材料未说明利用相似度统计识别重复结构并据此选定小节供注意力关注；正文虽已读至评估和参考文献部分，但不能据此推断整篇文献不存在该机制。
F1：原文确认该文以嵌入间余弦相似度构造自相似矩阵，并以标注片段标签相同与否生成真实矩阵作为训练目标；这表明其用相似关系建模音乐结构，但未确认其进一步以相似度统计专门探究重复结构。
F2：已读正文描述了自相似矩阵的构造、训练及评估，但没有说明据此确定结构相关小节并供细粒度注意力直接关注；因此该机制无法判断，不能由未见相关描述推断为不符。 (cards: card_561e50389b85678eea76206e)
  - wrk_9affbd08f173afb1377cdff5：已读摘要确认该文研究结构感知文本与纯文本的语言模型预训练，并考察全局注意力、注意力模式及下游任务表现；可用于有限比较其文档结构与选择性注意力研究背景。摘要未说明音乐相似度统计、音乐重复结构识别，或据此确定小节并供细粒度注意力直接关注的机制；这些关系仍无法由已读材料判断。
F1：摘要说明该文以结构感知文本语料研究语言模型预训练，但未说明使用音乐相似度统计探究重复结构；该特征与摘要所述机制的关系无法确认。
F2：摘要提及全局注意力及文档结构，却未说明依据相似度统计确定结构相关小节并使细粒度注意力直接关注；关键机制未在已读材料中确认。 (cards: card_32423d9cde0c857bb3569784)
  - wrk_fb65fc698b90b240683d5ba3：已读摘要及正文片段说明该文研究视觉场景识别中的显著性加权、剪枝，以及将显著与非显著区域分别编码后用多核学习组合；可用于比较其选择性关注和区域处理机制。已读内容未涉及音乐相似度统计、音乐重复结构或按此确定小节并供细粒度注意力使用，且正文仅部分读取，不能据此推断整篇文献均未涉及。
F1：已读正文描述以图像显著性图对局部视觉特征进行阈值筛选或加权，并分别处理显著与非显著图像区域；这些机制针对视觉场景识别，未确认使用音乐相似度统计来探究重复结构，因此该特征关系无法判断。
F2：已读正文说明显著性阈值用于筛选图像特征，并将显著和非显著区域的特征分别编码后以多核学习组合；未读材料确认依据音乐相似度统计确定结构相关小节并供细粒度注意力直接关注，故无法判断该特征是否披露。 (cards: card_d628deeac373d6b9d0696c0c)

**原文核验证据：**
  - rev_ev_35f7318664fe93754e5aebcd · wrk_40ef221ac0c08df93ce1d524 · parsed_5800cb5d9db8d8c3c6a30576 [0, 8000): 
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
  - rev_ev_6ff089e141c042b6c7cbe6e9 · wrk_40ef221ac0c08df93ce1d524 · parsed_5800cb5d9db8d8c3c6a30576 [8000, 16000):  or [24] in the case of a (time,time) SSM, which is our case).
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
  - rev_ev_064dcbd4af7d578be52dccd3 · wrk_40ef221ac0c08df93ce1d524 · parsed_5800cb5d9db8d8c3c6a30576 [16000, 24000): {S}}_{ij}^{\theta} .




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
  - rev_ev_0de3909a11d8bae520472fac · wrk_40ef221ac0c08df93ce1d524 · parsed_5800cb5d9db8d8c3c6a30576 [24000, 32000): ollowing we will compare our results with the ones previously published by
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
  - rev_ev_7d1df10e7dcb460fc5cdb9d5 · wrk_40ef221ac0c08df93ce1d524 · parsed_5800cb5d9db8d8c3c6a30576 [32000, 40000): -truth  \mathbf{S}_{ij}  and  \mathbf{n}_{i} .








4 Conclusion



In this work, we proposed a simple approach for dl-based msa algorithm: we learn an encoder  f^{\theta}  such that the resulting learned features allow to best approximate a ground-truth ssm; we jointly learn segmentation kernels that when applied to the estimated ssm we best approximate a ground-truth novelty score.
We also propose to learn relative features, i.e. features relative to a track, by introducing sa layers in our encoder.
According to HR3F, our results are either better than previous state-of-the-art (SA-Pop, SA-IA unsynchronous), similar (RWC-Pop-AIST) or worst (SA-Two).
Our approach has the advantage to be lightweight (around 500K parameters) and based on criteria which are semantically linked to the task of msa.
Future works will concentrate on making our approach applicable to finer temporal resolutions, therefore allowing improving our performances at HR.5F.








References



      
[1]

J. Foote, “Visualizing music and audio using self-similarity,” in Proc.
of ACM Multimedia, Orlando, Florida, USA, 1999, pp. 77–80.



      
[2]

G. Peeters and E. Deruty, “Is music structure annotation multi-dimensional ? a
proposal for robust local music annotation,” in Proc. of LSAS
(International Workshop on Learning the Semantics of Audio Signals), Graz,
Austria, 2009.



      
[3]

J. B. L. Smith, J. Burgoyne, I. Fujinaga, D. Roure, and J. S. Downie, “Design
and creation of a large-scale database of structural annotations,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Miami, Florida, USA, 2011.



      
[4]

B. McFee, O. Nieto, M. M. Farbood, and J. P. Bello, “Evaluating hierarchical
structure in music annotations,” Frontiers in Psychology, vol. 8, p.
1337, 2017.



      
[5]

M. Bruderer, M. McKinney, and A. Kohlrausch, “Structural boundary perception
in popular music,” in Proc. of ISMIR (International Society for Music
Information Retrieval), Victoria, Canada, 2006.



      
[6]

G. Peeters, A. Laburthe, and X. Rodet, “Toward automatic music audio summary
generation from signal analysis,” in Proc. of ISMIR (International
Society for Music Information Retrieval), Paris, France, 2002, pp. 94–100.



      
[7]

G. Peeters, D. Fenech, and X. Rodet, “MCIpa: A music content information
player and annotator for discovering music,” in Proc. of ISMIR
(International Society for Music Information Retrieval), Philadelphia, PA,
USA, 2008.



      
[8]

G. Peeters, F. Cornu, D. Tardieu, C. Charbuillet, J. J. Burred, M. Ramona,
M. Vian, V. Botherel, J.-B. Rault, and J.-P. Cabanal, “A multimedia search
and navigation prototype, including music and video-clips,” in Proc.
of ISMIR (International Society for Music Information Retrieval), Porto,
Portugal, October 2012.



      
[9]

M. Goto, K. Yoshii, H. Fujihara, M. Mauch, and T. Nakano, “Songle: A web
service for active music listening improved by user contributions.” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Miami, Florida, USA, 2011.



      
[10]

M. Mueller and N. Jiang, “A scape plot representation for visualizing
repetitive structures of music recordings,” in Proc. of ISMIR
(International Society for Music Information Retrieval), Porto, Portugal,
2012.



      
[11]

M. Mauch, K. Noland, and S. Dixon, “Using musical structure to enhance
automatic chord transcription,” in Proc. of ISMIR (International
Society for Music Information Retrieval), Kobe, Japan, 2009.



      
[12]

Z. Rafii and B. Pardo, “Repeating pattern extraction technique (repet): A
simple method for music/voice separation,” Audio, Speech and Language
Processing, IEEE Transactions on, vol. 21, no. 1, pp. 73–84, January 2013.



      
[13]

M. Fuentes, B. McFee, H. C. Crayencour, S. Essid, and J. P. Bello, “A music
structure informed downbeat tracking system using skip-chain conditional
random fields and deep learning,” in Proc. of IEEE ICASSP
(International Conference on Acoustics, Speech, and Signal Processing),
Brighton, UK, 2019, pp. 481–485.



      
[14]

J. Paulus, M. Müller, and A. Klapuri, “Audio-based music structure
analysis,” in Proc. of ISMIR (International Society for Music
Information Retrieval), Utrecht, The Netherlands, 2010.



      
[15]

G. Sargent, F. Bimbot, and E. Vincent, “A regularity-constrained viterbi
algorithm and its application to the structural segmentation of songs,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Miami, Florida, USA, 2011.



      
[16]

O. Nieto, G. J. Mysore, C.-i. Wang, J. B. Smith, J. Schlüter, T. Grill, and
B. McFee, “Audio-based music structure analysis: Current trends, open
challenges, and applications,” Transactions of the International
Society for Music Information Retrieval, vol. 3, no. 1, 2020.



      
[17]

J. Foote, “Automatic audio segmentation using a measure of audio novelty,” in
Proc. of IEEE ICME (International Conference on Multimedia and Expo),
New York City, NY, USA, 2000.



      
[18]

F. Kaiser and T. Sikora, “Music structure discovery in popular music using
non-negative matrix,” in Proc. of ISMIR (International Society for
Music Information Retrieval), Utrecht, The Netherlands, 2010.



      
[19]

B. McFee and D. P. W. Ellis, “Learning to segment songs with ordinal linear
discriminant analysis,” in Proc. of IEEE ICASSP (International
Conference on Acoustics, Speech, and Signal Processing), Florence, Italy,
2014.



      
[20]

M. Müller, N. Jiang, and P. Grosche, “A robust fitness measure for
capturing repetitions in music recordings with applications to audio
thumbnailing,” Audio, Speech and Language Processing, IEEE
Transactions on, vol. 21, no. 3, pp. 531–543, 2013.



      
[21]

J. Serrà, M. Müller, P. Grosche, and J. L. Arcos, “Unsupervised
Music Structure Annotation by Time Series Structure Features
and Segment Similarity,” IEEE Transactions on Multimedia,
vol. 16, no. 5, pp. 1229–1240, Aug. 2014.



      
[22]

K. Ullrich, J. Schlüter, and T. Grill, “Boundary Detection in Music
Structure Analysis using Convolutional Neural Networks,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Taipei, Taiwan, 2014.



      
[23]

T. Grill and J. Schlüter, “Music Boundary Detection Using Neural
Networks on Combined Features and Two-Level Annotations,” in
Proc. of ISMIR (International Society for Music Information
Retrieval), Malaga, Spain, 2015.



      
[24]

A. Cohen-Hadria and G. Peeters, “Music Structure Boundaries Estimation
Using Multiple Self-Similarity Matrices as Input Depth of
Convolutional Neural Networks,” in AES International Conference
on Semantic Audio, Erlangen, Germany, June, 22–24, 2017.



      
[25]

M. C. McCallum, “Unsupervised Learning of Deep Features for Music
Segmentation,” in Proc. of IEEE ICASSP (International Conference on
Acoustics, Speech, and Signal Processing), Brighton, UK, May 2019.



      
[26]

F. Schroff, D. Kalenichenko, and J. Philbin, “FaceNet: A unified embedding
for face recognition and clustering,” in 2015 IEEE Conference on
Computer Vision and Pattern Recognition (CVPR), Jun. 2015, pp.
815–823, iSSN: 1063-6919.



      
[27]

J.-C. Wang, J. B. L. Smith, W.-T. Lu, and X. Song, “Supervised metric learning
for music structure features,” in Proc. of ISMIR (International
Society for Music Information Retrieval), Online, November, 8–12 2021.



      
[28]

J.-C. Wang, Y.-N. Hung, and J. B. L. Smith, “To catch a chorus, verse, intro,
or anything else: Analyzing a song with structural functions.” in
Proc. of IEEE ICASSP (International Conference on Acoustics, Speech,
and Signal Processing), Virtual and Singapore, May 2022.



      
[29]

M. Buisson, B. McFee, S. Essid, and H.-C. Crayencour, “Learning multi-level
representations for hierarchical music structure analysis,” in Proc.
of ISMIR (International Society for Music Information Retrieval), 2022.



      
[30]

J. Salamon, O. Nieto, and N. J. Bryan, “Deep emb
  - rev_ev_40f5a62e1beaf4db57e842d1 · wrk_cce8f9e40216e66f5f8ac772 · parsed_3a4ce6a5c3aa53caf9b31cf3 [0, 8000): 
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
  - rev_ev_944535f46ea2e2c16914b2aa · wrk_cce8f9e40216e66f5f8ac772 · parsed_3a4ce6a5c3aa53caf9b31cf3 [8000, 13636): re the obtained Loss  \mathcal{L}  (lower is better) and auc (higher is better) .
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



    




  - rev_ev_2f5b88611833022f7e85ec94 · wrk_9affbd08f173afb1377cdff5 · abs_83ac2baf4c7df71ffab50143 [0, 1167): Most state-of-the-art techniques for Language Models (LMs) today rely on transformer-based architectures and their ubiquitous attention mechanism. However, the exponential growth in computational requirements with longer input sequences confines Transformers to handling short passages. Recent efforts have aimed to address this limitation by introducing selective attention mechanisms, notably local and global attention. While sparse attention mechanisms, akin to full attention in being Turing-complete, have been theoretically established, their practical impact on pre-training remains unexplored. This study focuses on empirically assessing the influence of global attention on BERT pre-training. The primary steps involve creating an extensive corpus of structure-aware text through arXiv data, alongside a text-only counterpart. We carry out pre-training on these two datasets, investigate shifts in attention patterns, and assess their implications for downstream tasks. Our analysis underscores the significance of incorporating document structure into LM models, demonstrating their capacity to excel in more abstract tasks, such as document understanding.
  - rev_ev_5c8accb78dda398d82f41521 · wrk_fb65fc698b90b240683d5ba3 · parsed_6ccf2bfe4c3b602d76329dee [0, 8000): 
Is Bottom-Up Attention Useful for Scene Recognition?



Samuel F. Dodge

  
Lina J. Karam


Affiliation: Arizona State University

School of Electrical, Computer and Energy Engineering

Tempe, Arizona, USA

{sfdodge,karam}@asu.edu



Abstract

    
The human visual system employs a selective attention mechanism to understand the visual world in an efficient manner. In this paper, we show how computational models of this mechanism can be exploited for the computer vision application of scene recognition. First, we consider saliency weighting and saliency pruning, and provide a comparison of the performance of different attention models in these approaches in terms of classification accuracy. Pruning can achieve a high degree of computational savings without significantly sacrificing classification accuracy. In saliency weighting, however, we found that classification performance does not improve. In addition, we present a new method to incorporate salient and non-salient regions for improved classification accuracy. We treat the salient and non-salient regions separately and combine them using Multiple Kernel Learning. We evaluate our approach using the UIUC sports dataset and find that with a small training size, our method improves upon the classification accuracy of the baseline bag of features approach.

  



1 Introduction



When presented with the visual world, the human visual system (HVS) is bombarded with more information than can be processed with its limited resources, and perhaps more information than it actually needs. It is impossible to process all of this information simultaneously. Thus the visual system must selectively choose regions of the scene to focus its attention on. The remaining information is still processed, but at a lower acuity than the attended regions [1]. This mechanism enables fast scene understanding; the HVS can quickly locate the regions of interest and then parse the scene.




Much work has been done to attempt to model the bottom-up portion of the selectivity mechanism [2, 3]. In these models, low-level image features are pooled in a way that computes saliency by modeling the center surround [4, 5] or similar mechanism [6] of the HVS. Recently, these models have begun to see use in computer vision applications [7, 8]. Computer vision systems are very much under similar constraints as the HVS, and thus the same kind of selectivity mechanism can prove useful. Most often, saliency is used as a sort of preprocessing stage to reduce the amount of irrelevant information to be processed.




This paper consists of two main parts: an evaluation of models for saliency-based feature pruning and weighting, and a description of a new technique for improving classification performance using saliency. We first evaluate saliency pruning and saliency weighting using five saliency models. Although there are many evaluations of saliency models on predicting eye tracking [2], little effort has been made to evaluate different saliency models for a computer vision recognition task. However, from this evaluation we conclude that both saliency pruning and weighting do not yield higher classification accuracy because they discard potentially useful information. Given this, we then propose a new method to improve recognition performance. Our approach incorporates both the salient regions and the non-salient regions for classification. We show that this approach yields improved classification accuracy over a baseline bag of words approach.






2 Bottom-Up Saliency for Descriptor Pruning



2.1 Previous Work



In previous work, saliency has been used as prior information to prune the object search space [7], or prune local features [9, 10, 8]. The idea here is that what is salient is the most important for recognition, while the non-salient regions consist of distracting information that lowers recognition performance.




In one of the first approaches that incorporates saliency in computer vision, Rutishauser et al. [7] use bottom-up saliency to generate a region of interest for use in object recognition. In this region a traditional SIFT-based algorithm is used to recognize the object. The authors show that using saliency gives a higher ROC score, however it is not difficult to imagine situations where the desired object does not fall into the salient area of interest and this method would fail.




Similarly, Borji and Itti [9] use saliency to prune dense SIFT-based and C2 features for the application of scene recognition. Although the saliency pruning significantly decreases the number of local features that must be processed, the overall classification accuracy decreases as well. Moreover, the authors use only the Itti model and do not evaluate the performance of other models.




More recently, Khan et al. [10] use category-specific color saliency to weight, rather than prune, shape-based features. This weighting achieves superior results compared with combining shape and color in an early fusion or late fusion approach. It is worth noting that the authors incorporate both top-down and bottom-up saliency in their approach. However, their approach largely ignores the non-salient regions, and thus it may not work as well on different datasets.




Siagian and Itti [11] showed that rather than using saliency to prune other features, the saliency itself can be used as a feature. The authors use saliency to form both a local feature and a global (gist) feature. Their approach is specific to the Itti model, and may not generalize to other saliency models. They report encouraging results for the application of scene recognition.




Kienzle et al. [12] learn a spatio-temporal interest point detector from eye tracking data. They then use this trained interest point detector to classify videos of human activities, and achieve a greater classification accuracy than when using other detectors.




Most closely related to our work, Vig et al. [8] find that weighting histogram based features by spatio-temporal saliency improves the performance of action recognition in videos. They also use context as an additional feature, however their results show that their saliency model does no better than a Gaussian center bias model. They do show that using eye tracking data to weight features achieves higher classification accuracy than using Gaussian model, meaning that there is much room for improvement.






2.2 Procedure for Evaluation of Saliency Weighting and Pruning





 Refer to caption 
(a) Badminton


 Refer to caption 
(b) Bocce ball


 Refer to caption 
(c) Croquet


 Refer to caption 
(d) Polo



 Refer to caption 
(e) Rock Climbing


 Refer to caption 
(f) Rowing


 Refer to caption 
(g) Sailing


 Refer to caption 
(h) Snowboarding



Figure 1: The UIUC sports dataset [13] consists of 8 categories. Most of the images have clear salient objects or regions.







(a) Image
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	




(b) Itti [4]
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	




(c) GBVS [5]
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	




(d) RARE [6]
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	




(e) AWS [14]
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	

 Refer to caption 
	



Figure 2: Comparison of saliency maps on UIUC sports dataset. Some of the models do not perform well on certain images because they will label shadows or portions of the background as salient.


To the best of our knowledge there does not exist an evaluation of techniques for using saliency to prune descriptors. Is it best to weight descriptors? Or prune them? Furthermore, what is the best model to use? Does the performance vary significantly from model to model?




To answer these questions, we consider the basic bag of features framework with spa
  - rev_ev_5cadd9f282975d71856a90be · wrk_fb65fc698b90b240683d5ba3 · parsed_6ccf2bfe4c3b602d76329dee [8000, 16000): tial pyramid matching (SPM) [15]. In the bag of features framework, an image is described in terms of the relative occurrence of quantized local image features. First, SIFT features are computed in a dense grid at multiple scales. From all SIFT patches in the training set, vector quantization is used to form a codebook of  m  representative codewords. A feature vector is formed by assigning patches to the nearest codeword and forming a histogram of the occurrence of codewords. This histogram is calculated at different divisions of the image in a pyramid structure. All of the histograms are concatenated together to form a feature vector for a single image. Finally, we use a support vector machine with a  \chi^{2}  kernel for classification.




In this paper we first evaluate two methods for incorporating saliency into this bag of words framework:


1. 

Saliency Thresholding In this approach we take only the  n  features with corresponding highest saliency values.  n  can be seen as a parameter that affects the tradeoff between computation time and classification accuracy.




2. 

Saliency Weighting In this approach, we first normalize the saliency map so that the maximum is 1. Then we weight each feature by its corresponding saliency value. Unlike the first approach, this method does not yield any benefit in terms of computation time. However, we test it to see if classification accuracy improves.








These two approaches are representative of the general strategy for incorporating saliency in scene recogntion.






2.3 Results





 20  40  60  80  100  50  60  70  80 Percent of Descriptors Kept (%)Classification Accuracy (%)GaussGBVS [5]RARE [6]Itti98 [4]AWS [14]
(a) Pruning with top  n  points



 Refer to caption 
(b) Weight by saliency



Figure 3: Saliency weighting and pruning on the UIUC sports dataset with 30 training samples. Pruning by saliency (a) can achieve good accuracy while discarding many of the features. Weighting by saliency (b) offers no advantages in this dataset over the baseline SPM approach [15].


We evaluate saliency pruning and weighting on the UIUC sports dataset [13] (Figure 1). The dataset consists of 8 categories: rowing, polo, snowboarding, sailing, badminton, bocce ball, croquet, and rock climbing. Each category contains between 137 and 250 images. All of the images include a clear salient object, namely the person(s) playing the sport.




Here we discuss the parameters used for the bag of words approach. First the images are resized to a common height of 480 pixels. The width is allowed to vary so that the aspect ratio of the image does not change. SIFT features are calculated on a dense grid of two pixels at scales 4, 6, 8, and 10. In forming our codebook we use 600 codewords. We run k-means five times with different initial clusters, and take the codebook with the minimal energy. Spatial pyramid matching with 3 levels is used to create a feature vector for an image. We use the VLFeat library [16] to construct the features, and LibLinear [17] for classification.




We consider five saliency models that are representative of bottom-up models (Figure 2). The Itti98 model is a classical approach that implements the center surround feature response and the feature integration theory [4]. We use the implementation provided by the GBVS package [5]. Graph based visual saliency (GBVS) [5] is an extension of the Itti98 model that uses random walks on a graph to determine saliency. The RARE [6] model predicts saliency using both a local and global rarity function with low and mid-level features. Finally, Adaptive Whitening Saliency (AWS) [14] is a more recent model that has been found to achieve the highest performance in a recent survey paper [2]. We also consider a simple Gaussian blob as a model. The photographer’s bias tends to place objects of interest near the center of the image, so the Gaussian blob models this bias.




To test the classification performance of these models, we train on 30 random images and test on the remaining images. We repeat this five times and average the results. Figure 3 shows the results for both pruning descriptors and weighting by saliency. For pruning descriptors the simple gaussian model gives the best performance. This can be attributed to a strong photographer’s bias in the dataset. GBVS does well for the same reason: it has a center bias built in. Surprisingly, the AWS model performs poorly in saliency pruning and saliency weighting despite good performance on eye tracking datasets.








3 Combining Salient and Non-salient Regions for Improved Performance


 Refer to caption 
Figure 4: Overview of the proposed saliency weighted approach.  T  represents the combined operation of thresholding the saliency map and multiplying with the original image to obtain salient and non-salient regions.


Descriptor pruning remains popular because it can yield significant computational savings without a significant loss of classification performance. However, the pruning based methods may discard a significant amount of useful information that could be useful to encode the context of the scene. For example, in the UIUC sports dataset the salient region might be a snowboarder, but the rest of the image (the mountain and the snow) may tell just as much about the action in the image. Thus we propose to combine information from the salient and non-salient areas of the scene to achieve higher classification accuracy.




It is well known in the computer vision community that context can improve object or scene recognition. Galleguillos and Belongie [18] provide an overview of the use of context in computer vision. Here we discuss more recent work. Marat and Itti [19] use HMAX and gist features to encode the object and its context. They find that context significantly improves performance on a synthetic database. Marszaek and Schmid [20] attempt to learn foreground and background, and then suppress background features. In our approach we use a low-level model of the attention mechanism of the human visual system to separate the region of interest from the contextual information. This is both biologically motivated, and may be more computationally efficient than the pure computer vision approaches.




We again use the basic bag of features framework described in Section 2 as our baseline. In our approach, we first compute the saliency of the image. The image is then divided into salient regions and non-salient regions using a simple threshold. Two separate bag of features histograms are formed using spatial pyramids [15]: one for the salient regions and one for the non-salient regions.



 5  10  15  20  25  30  35  70  75  80  85 Number of Training SamplesClassification Accuracy (%)AWS[14]RARE[6]GBVS[5]Itti98[4]Gauss
Figure 5: Recognition performance on UIUC sports dataset with different models using our proposed method. The AWS model yields the best performance for all number of training sizes.


Next we must learn the relative influence of the information in the salient and non-salient regions. We treat each part separately and use multiple kernel learning (MKL) [21] to combine the information. Multiple kernel learning attempts to find the best linear combination of SVM kernels. In our case we have 2 kernels: one corresponding to SPM features for the salient areas, and the other corresponding to SPM features for the non-salient areas. Specifically the MKL algorithm finds the optimal  K^{*} :







	
 K^{*}=\alpha K_{s}+(1-\alpha)K_{ns} 	
	





where  K_{s}  is the  \chi^{2}  kernel for the salient regions and  K_{ns}  is the  \chi^{2}  kernel for the non-salient regions. The MKL algorithm finds the optimal  \alpha . In our experiments, we use a version of the Liblinear MKL Matlab library11
            1
            
            
          By Ming-Hen Tsai. Available at http://www2.csie.ntu.edu.tw/~b95028/software/liblinear-mkl/index.php that has been modified for use with custom kernel

### NP-3 · 比较证据不足，尚不能作出新颖性判断

针对音乐时序特点构造位置表示：以小节和节拍信息编码位置，并与 token 表示拼接后经线性层映射，替代仅依据 token 序列绝对位置的表示方式。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片均未确认目标所述的音乐小节与节拍 embedding，也未确认将其与 token embedding 拼接后经线性层生成最终 token 表示。卡片涉及一般序列位置编码、注意力机制、多模态传输或三维空间位置编码，但其已审阅材料不足以判断目标的两项关键机制是否已由相关文献披露。因而既不能据此认定存在差异，也不能判断是否有单篇文献披露完整组合；多篇文献分别涉及位置编码或线性投影亦不足以证明完整组合的新颖性。  
**置信度：** 0.98  
**报告摘要：** 已有文献讨论一般序列位置编码、位置—频率表示、注意力中的 token 能量门控，以及三维点云空间位置编码；多模态传输研究也涉及 token embedding 的线性投影。这些内容与本查新点在位置表示或 token 处理方面存在有限关联，但现有材料未确认使用音乐小节和节拍 embedding 编码时序位置，也未确认将其与 token embedding 拼接后经线性层映射为最终表示。由于两项关键机制及其组合均未得到充分核实，目前不足以作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_0edb8902f296de40994fd7c3：已读摘要及正文片段可用于有限比较：该文讨论语言模型的位置表示，说明正弦位置编码、绝对位置编码及相对位置编码的机制，并分析位置表示的组合性；但已读材料未涉及音乐小节或节拍 embedding，也未确认将此类信息与 token embedding 拼接后经线性层生成最终表示。
F1：已读正文描述的是一般序列位置编码及其在语言模型中的应用，没有说明以音乐小节和节拍 embedding 表示时序位置；因此该特征的机制无法确认。
F2：已读正文提及将正弦位置编码加到 token 表示，以及其他位置编码方案，但未确认把小节、节拍信息与 token embedding 拼接并经线性层映射为最终表示；该具体机制仍无法判断。 (cards: card_c143e07ae69dceb02ef806cb)
  - wrk_2d5fe7ecb0113cdea68e7875：已读摘要及正文片段可用于有限比较：文献描述了多模态 token embedding、文本分支线性投影、非文本序列池化与全连接映射，以及接收端 token 拼接；这些内容支持判断其关注的是无线传输与跨模态对齐机制。已读部分未涉及音乐小节或节拍位置编码，也未说明将此类信息与 token embedding 拼接后映射；因此不能据此确认相关机制，也不能推断整篇文献没有披露。
F1：已读正文说明文本编码器产生 token embedding，非文本序列经滑动窗口均值池化和全连接层处理，但没有说明音乐小节或节拍 embedding 用于时序位置；该特征的机制未获确认，已读片段不足以判断。
F2：正文中的文本线性投影用于将冻结编码器输出映射为供发送模块使用的 token embedding，非文本分支的全连接层则映射池化序列维度；已读内容未说明拼接小节、节拍信息，也未确认该线性映射生成包含这些位置特征的最终 token 表示，故不足以判断。 (cards: card_46e64744ceab942677bead2c)
  - wrk_91de6c6b1edbaeeb8ec4cf5b：已读摘要及方法正文片段确认该文提出以学习的 Morlet 小波编码替代固定正弦位置编码，并说明其位置表示及与注意力的结合方式；这些材料可用于比较一般 Transformer 位置编码机制。但已读内容未确认音乐小节或节拍 embedding，也未确认将此类信息与 token embedding 拼接后经线性层映射的机制，因此对这两项特征的比较仍有限。
F1：正文将该文的 MoPE 描述为学习的高斯窗小波位置编码，并给出按位置及 embedding 维度计算的编码形式；已读片段未说明使用音乐小节或节拍 embedding，故不足以确认该特征，亦不能据此认定不符。
F2：已读正文说明 MoPE 提供位置—频率表示，并称其与 EGA 分别作用于位置编码和注意力计算；未见将小节、节拍信息与 token embedding 拼接并经线性层映射为最终 token 表示的机制，因此无法判断该特征。 (cards: card_dd8ffe387df5c14568e21b7c)
  - wrk_3463a88d582e29caecbc263e：已读摘要及方法、实验部分可用于有限比较：该文明确描述以 token embedding 的线性投影估计谱能量，并据此门控注意力中的 value 聚合；还说明其因果约束及若干能量估计变体。已读材料未涉及音乐小节或节拍位置表示，也未描述将此类信息与 token embedding 拼接后映射为最终 token 表示；这些机制与该文所述注意力能量门控的关系不能据此确定。
F1：已读原文描述的是沿 token 位置处理 embedding 信号，并以谱能量门控注意力；没有说明使用音乐小节或节拍 embedding 表示时序位置，因此不足以判断该特征。
F2：原文所述线性投影用于估计 token embedding 的谱能量，随后对注意力权重门控并重新归一化；未说明拼接小节、节拍信息与 token embedding，也未说明将拼接结果映射为最终 token 表示，因此不足以判断该特征。 (cards: card_15c6daff45a65aed63b6ce2b)
  - wrk_12415c584d84b8f47550531e：已读摘要确认该文提出用于3D点云的3D-GS-RoPE，以在自注意力中编码3D空间关系，并以线性投影替代稀疏卷积式patch embedding；这些内容可用于有限比较其位置编码及投影设计。摘要未说明音乐小节或节拍嵌入，也未说明将位置嵌入与token嵌入拼接后映射为最终token表示，因此相关机制仍无法确认。
F1：摘要称该文采用3D-GS-RoPE在自注意力中编码3D空间关系，但未说明使用小节和节拍嵌入表示音乐时序位置；仅凭空间位置编码无法确认该特征。
F2：摘要提到线性投影替代稀疏卷积式patch embedding，但未说明将位置与token嵌入拼接后再映射为最终token表示；该投影描述不足以确认所述拼接机制。 (cards: card_ac35e0aa6f6504bdf400e028)

**原文核验证据：**
  - rev_ev_362fe3c230ebdcb4037897f8 · wrk_0edb8902f296de40994fd7c3 · parsed_7bb5f3edf960555d5b6fd807 [0, 8000): 
The Impact of Positional Encodings on Multilingual Compression



Vinit Ravishankar

Affiliation: Language Technology Group

Affiliation: University of Oslo

Affiliation: Norway

Email: vinitr@ifi.uio.no

  
Anders Søgaard

Affiliation: Department of Computer Science

Affiliation: University of Copenhagen

Affiliation: Denmark

Email: soegaard@di.ku.dk



Abstract

    
In order to preserve word-order information in a non-autoregressive setting, transformer architectures tend to include positional knowledge, by (for instance) adding positional encodings to token embeddings. Several modifications have been proposed over the sinusoidal positional encodings used in the original transformer architecture; these include, for instance, separating position encodings and token embeddings, or directly modifying attention weights based on the distance between word pairs. We first show that surprisingly, while these modifications tend to improve monolingual language models, none of them result in better multilingual language models. We then answer why that is: Sinusoidal encodings were explicitly designed to facilitate compositionality by allowing linear projections over arbitrary time steps. Higher variances in multilingual training distributions requires higher compression, in which case, compositionality becomes indispensable. Learned absolute positional encodings (e.g., in mBERT) tend to approximate sinusoidal embeddings in multilingual settings, but more complex positional encoding architectures lack the inductive bias to effectively learn compositionality and cross-lingual alignment. In other words, while sinusoidal positional encodings were originally designed for monolingual applications, they are particularly useful in multilingual language models.

  









1 Introduction



Multiple recent papers have attempted to pinpoint precisely what components of multilingual language models enable cross-lingual transfer. Pires et al. (2019) show that although wordpiece overlap tends to improve cross-lingual transfer performance, even languages with different scripts (and no shared subwords) may enable zero-shot transfer. Wu and Dredze (2019) report similar results on a wider range of tasks.
Artetxe et al. (2020) show that neither a shared vocabulary nor joint multilingual pre-training are necessary to train successful multilingual models. K et al. (2020) find that model depth is a contributor to transfer performance, but that reducing the number of self-attention heads does not have much of an effect.




Our starting point is Dufter and
Schütze (2021), who claim that a) multilingual compression is caused by forced parameter sharing across languages, and that b) positional encodings play a significant role in the creation of a multilingual space, even in the absence of shared subwords and shared special tokens, like delimiters.







Sinusoidal	
See §2	
Vaswani et al. (2017)	


Absolute	
 ((w_{i}+p_{i})W^{Q,1}) 	
Devlin et al. (2019)	


	
 ((w_{j}+p_{j})W^{K,1})^{\top} 	
	


TUPE	
 (x_{i}^{l}W^{Q,l})(x_{j}^{l}W^{K,l})^{\top}+ 	
Ke et al. (2020)	


	
 (p_{i}U^{Q})(p_{j}U^{K})^{\top} 	
	


TUPE(r)	
… +b_{j-i} 	
	


Relative(k)	
 (x_{i}W^{Q})(x_{j}W^{K}+a_{ij})^{\top} 	
Shaw et al. (2018)	


Relative(k/q)	
 (x_{i}W^{Q}+a_{ij}) 	
Huang et al. (2020)	


	
 (x_{j}W^{K}+a_{ij})^{\top} 	
	



Table 1: We compare six positional encodings and their impact on cross-lingual generalization in multilingual language models


Contributions



We build on Dufter and
Schütze (2021) and demonstrate, through a series of experiments on synthetic and real data, that the choice of positional encoding mechanism has a significant effect on cross-lingual model performance: While many positional encodings have been proposed in monolingual settings as improvements over sinusoidal or absolute positional encodings, originally proposed in Vaswani et al. (2017) and Devlin et al. (2019), including untied positional encodings (TUPE; Ke et al. (2020)) and relative positional encodings Shaw et al. (2018); Huang et al. (2020), none of these better facilitate cross-lingual compression or sharing. In fact, multilingual language models trained with untied or relative positional encodings exhibit much worse cross-lingual performance. We show that this is because sinusoidal embeddings facilitate compositionality, which we argue is particularly important for cross-lingual compression. We present a method for quantifying the compositionality of positional encodings, and find additional evidence for this hypothesis in word-position correlations and ablation studies. We are, to the best of our knowledge, the first to show this asymmetry between monolingual and multilingual language model training. Our experiments rely on the protocols in Dufter and
Schütze (2021), but in addition to simple experiments with their Bible data, we also replicate all our experiments on Wikipedia data. Rather than relying on deterministic perturbations of data, as in Dufter and
Schütze (2021) and Sinha et al. (2021), we make novel use of Galactic Dependencies Wang and Eisner (2016) in our experiments. Based on our experiments, we recommend caution when adopting methods developed for monolingual language models when training multilingual models, as well as that future work on positional encoding mechanisms also provides evaluations in multilingual settings.








2 Positional encodings



Positional encodings have been a mainstay of non-autoregressive transformer-based models right since Vaswani et al. (2017) first proposed the transformer architecture. The motivation being that given that transformers11
            1
            
            
            
          Note that we use ”transformers” as shorthand for transformer encoders used for masked language modelling. are order-invariant (as opposed recurrent or convolutional networks), there must be some injection of word order into the encoder.
Rather than using conventional "embeddings", Vaswani et al. (2017) use fixed sinusoidal position encodings, where each dimension characterises a sinusoidal waveform of a fixed frequency. Specifically, each encoding  p  is given as:




	
 \displaystyle p_{(pos,2i)} 	
 \displaystyle=sin(pos/10000^{2i/d_{\mathrm{model}}}) 	
	


	
 \displaystyle p_{(pos,2i+1)} 	
 \displaystyle=cos(pos/10000^{2i/d_{\mathrm{model}}}) 	
	


where  pos  is the position and  i  is the dimension. They add these encodings to token representations before passing the sum to the first layer of the self-attention mechanism.




Several alternatives to sinusoidal encodings have been proposed since Vaswani et al. (2017). Most multilingual models tend to use BERT-style (Devlin et al., 2019) learnt absolute positional encodings, where a unique vector is learned and assigned to each position; these vectors are then added to word representations before being passed to the self-attention mechanism.




As an alternative to such position representations, where every position is represented by a unique vector, relative positional encodings have been proposed (Shaw et al., 2018; Huang et al., 2020). Rather than assigning representations to tokens based on their position, relative positional encoding involves assigning representations to position-position pairs; typically, these encodings are calculated separately and added to the attention matrix. We evaluate both the encodings proposed in Shaw et al. (2018) and the encodings proposed in Huang et al. (2020) in our experiments below.




He et al. (2021) propose eliminating position-position correlations, and using separate parameters for word and position representations; Wang et al. (2019) propose using dependency trees instead of raw sequential positions. Ke et al. (2020) recommend eliminating the addition operation in BERT-style representations; they argue that word-position correlations are effectively nil, and that the addition introduces unnecessary noise. We evaluate two untied positional encodings proposed in 
  - rev_ev_0baed088b29c7716da81d829 · wrk_0edb8902f296de40994fd7c3 · parsed_7bb5f3edf960555d5b6fd807 [8000, 16000): Ke et al. (2020) (TUPE). TUPE modifies absolute representations by a) untying word-position correlations; b) using a separate set of parameters for positional attention and c) untying [CLS] tokens from positions.




We refer to recent surveys (Dufter et al., 2021; Wang et al., 2021) for a more detailed treatment of position encoding methods. We provide a summary of our methods in Table 1.  W^{Q,l}  and  W^{K,l}  represent the query/key weights for the attention mechanism at some layer  l , and  a_{ij}  or  b_{j-i}  are learnt vectors corresponding to the offset  j-i . Note that the untied position-position term  (p_{i}U^{Q})(p_{j}U^{K})^{\top}{}  is added at every layer.




The above positional encodings have been introduced in the context of monolingual pretrained language models, and there has been only a limited amount of work addressing the effect of positional encodings on multilingual models.
Liu et al. (2020a) find that positional information tends to hurt machine translation, as the encoder learns a word-order bias towards the source languages.22
            2
            
            
            
          The results in Liu et al. (2020a) apply to zero-shot generalization of fine-tuned, task-specific models and not to how multilingual language models are pretrained. In their experiments, they rely on a pretrained language model with absolute positional encodings. In fact, what they show is that freezing these during fine-tuning helps cross-lingual zero-shot generalization.
Artetxe et al. (2020) find that language-specific positional representations help in an adapter-based training scenario.
Ding et al. (2020) attempt to account for structural differences between languages by using bracketing transduction grammar trees to reorder position labels (and find that it helps).
Liu et al. (2020b) find that models that are relatively agnostic to word-order tend to perform better in cross-lingual settings; they hypothesise that large multilingual encoders, being trained on languages with drastic differences in word orders, tend to have order-agnostic positional encodings, and thus discourage fine-tuning positional encodings downstream. Contemporaneous with this work, Sinha et al. (2021) show that positional information is important for monolingual models even given unnatural, randomly shuffled word ordering.




Dufter and
Schütze (2021) present a set of experiments training smaller language models on bilingual corpora, consisting of the same corpus in English and "fake-English", which is English with a shifted BPE vocabulary. They evaluate retrieval and translation scores at different layers; gold alignments are easy to derive given that the corpora are effectively parallel corpora, and that the vocabularies for both halves are effectively the same. As we build on these experiments, we adopt slightly simplified notation, and denote vocabulary-shifted corpora with square brackets, eg. [en].



 Refer to caption 
Figure 1: Main results: While untied and relative positional encodings are superior to sinusoidal and absolute positional encodings in the monolingual setting, they are clearly worse in the multilingual setting, especially for structurally different languages. The multilingual (ML) scores are computed as in Dufter and
Schütze (2021). Note also that results are averages across seven different word orders (see §3).




3 Experiments



Galactic Dependencies



A drawback of the multilingual experiments presented in Dufter and
Schütze (2021) is that en and [en] effectively have the same structure. While the authors attempt to control for this in additional experiment where word order in [en] is completely reversed, this does not resemble realistic differences across languages. Using true multilingual corpora is, however, difficult: our retrieval and translation tasks are easy to bootstrap precisely because we have faux-parallel corpora, with effectively pre-aligned vocabulary.




To induce structural diversity in our corpora, therefore, we reorder our corpora using Galactic Dependencies (GD) models (Wang and Eisner, 2016). Briefly, GD models sample ordering statistics based on dependency relations for the dependants of verbs and/or nouns from some superstrate language xx; when applied to sentences in some substrate language (in the context of our experiments, en), the models reorder dependants of verb and/or noun nodes to match the ordering statistics of the substrate language they were trained on. We opt to reorder both nominal and verbal arguments, and follow the authors in denoting the sampling operation with a  \sim , giving us for eg. en \sim xx for an English language corpus, with dependent order statistics adapted from some language xx. Table 2 contains an example sentence and some of its reorderings.




Note that GD reordering only works for projective sentences, and rather than retain un-reordered non-projective sentences, we exclude them from all our corpora.








en	
So there were fourteen generations from Abraham to David .	


en \sim ar	
. there were So generations fourteen from Abraham to David	


en \sim de	
there were So from Abraham to David fourteen generations .	


en \sim eu	
there were So David to Abraham from generations fourteen .	


en \sim fi	
Abraham from David to fourteen generations there were So .	


en \sim fr	
fourteen generations from Abraham to David were there So .	


en \sim hi	
there So David to Abraham from fourteen generations were .	


en \sim sv	
there were So generations from Abraham to David fourteen .	





Table 2: An example sentence from the easy-to-read Bible with its GD reorderings.


This approach, while simple and useful, does have several limitations. Predominantly, because our reordering is fundamentally syntactic/structural, our fake languages still maintain both the morphology of the source language (English in our case), and the same vocabulary distribution. Thus, although scrambling ought to affect context and neighbourhoods, an English token and its corresponding fake token have exactly the same unigram distribution.






Training



Our model of choice is an underparameterised BERT, as in Dufter and
Schütze (2021). We train multiple such underparameterised BERT models, each with a different encoding mechanism from Section 2, on two bilingual corpora:





en + [en]


- a bilingual corpus comprised of English, and a fake vocab-shifted English.



en + [en \sim xx]


- a bilingual corpus comprised of English, and a fake English that has had its constituents reordered to match the distribution of some language xx.







We reorder our English starting point according to seven different faux-languages (just "languages" for brevity): Arabic, German, Basque, Finnish, French, Hindi and Swedish. Note that given that our starting point was English, there was no way for us to control for morphological differences; as such, languages with freer word order (like Basque) are likelier to make our English corpora ambiguous.




We use two corpora in this work: the first is the Bible splits from Dufter and
Schütze (2021), with the English easy-to-read Bible as the training split, and the KJV Bible as validation. The second corpus uses the English Wikipedia as the training split, and Common Crawl as validation. We present corpus statistics in Table 3. For each corpus, we learn and apply a BPE vocabulary of size 2048.







	
Train	
Validation	




Bible	
30602	
9080	


Wikipedia	
50000	
20000	



Table 3: Corpus sizes in sentences (two languages per corpus)


Following Dufter and
Schütze (2021), our BERT models all have a single head and 12 layers. We reduce the dimensionality of the encoder layers to 64, and the feed-forward layers to 256. Each model is trained for 100 epochs with three different random seeds (0, 42 and 100), giving us a total of 7 languages x 6 encoding methods x 3 seeds x 2 corpora = 252 models. We implement our code33
              3
              
              
       
  - rev_ev_c360a84b7afc52e7cdd37973 · wrk_0edb8902f296de40994fd7c3 · parsed_7bb5f3edf960555d5b6fd807 [16000, 24000):        
            github.uio.no/vinitr/multilingual-position in the transformers library (Wolf et al., 2020). For learned absolute and the two relative encoding models, we use the default implementations, that scale attention operations by a scaling factor of  \frac{1}{\sqrt{d}} . For our untied models, we adjust our scaling factor to  \frac{1}{\sqrt{2d}}  as in the original paper (Ke et al., 2020). For sinusoidal representations, while Vaswani et al. (2017) multiply token embeddings by  \sqrt{d}  to avoid drowning them out with the  [-1,1]  sinusoidal encoding range, we find that our default embedding size is too small for this to have an effect, and instead scale up token embeddings by  2\sqrt{d}  before adding positional encodings.




For all parameterised encoding models except TUPE (relative), we use a maximum of  k=512  positions; the concrete transformers implementation of the relative methods means that this gives us 1023 total offsets. 44
              4
              
              
              
            In line with Shaw et al. (2018), we also attempted to use  k=16  for the relative key model, but saw no difference in results. For TUPE (relative), we use a maximum of  k=128  positions, divided into 32 bins with logarithmically increasing bin sizes; this is taken from the original implementation in Ke et al. (2020).








4 Evaluation



We adopt Dufter and
Schütze’s (2021) evaluation pipeline, evaluating each of our models at layers 0 and 8; we also describe a multilingual score, which is defined as the average accuracy for the retrieval and translation tasks, at layers 0 and 8. We also measure perplexity, both on the monolingual first half of the corpus, and on both halves combined. Note that true perplexities for masked language models are intractable (Wang and Cho, 2019; Salazar et al., 2020). We use a trivial approximation and calculate perplexity based on the prediction loss for each masked token; note that while these suffice for comparison purposes, they are not true perplexities and should not be taken as such outside the context of these experiments.








	
Wiki/CC	
Bible	


Embedding	
Perplexity	
Retrieval	
Translation	
ML score	
Perplexity	
Retrieval	
Translation	
ML score	


Full	
L1	
0	
8	
0	
8	
Full	
L1	
0	
8	
0	
8	




Sinusoidal	
66.73	
63.96	
37.43	
97.29	
77.03	
64.07	
68.95	
215.77	
186.53	
4.82	
54.09	
47.09	
27.62	
33.4	


Absolute	
66.35	
63.44	
52.35	
96.53	
76.05	
53.62	
68.59	
229.28	
201.88	
9.62	
52.51	
47.6	
19.36	
32.27	


TUPE (absolute)	
61.4	
58.77	
9.61	
84.72	
65.89	
36.57	
48.07	
239.48	
210.16	
1.65	
28.86	
28.85	
8.12	
16.87	


TUPE (relative)	
59.81	
56.96	
16.25	
88.5	
71.7	
40.54	
53.89	
221.04	
194.58	
2.54	
41.34	
40.39	
13.92	
24.55	


Relative (key)	
55.98	
52.5	
20.2	
87.36	
73.09	
31.38	
53.09	
193.49	
166.75	
2.18	
28.46	
30.43	
10.25	
17.83	


Relative (key/query)	
55.28	
51.83	
21.24	
88.04	
73.58	
34.42	
54.64	
191.23	
164.41	
2.4	
31.6	
34.26	
13.03	
20.32	





Table 4: Detailed results, averaged across our faux-languages. Best results per metric in bold.


We present our results (averaged out over faux-languages) in Figure 1, with full results in Appendix C. As expected, the more recent positional encodings are superior to sinusoidal or absolute positional encodings in the monolingual setting; but somewhat surprisingly, sinusoidal and absolute positional encodings are clearly outperforming the more recent approaches in the multilingual setting. We also note that the gap in multilingual performance only grows larger when a different word order is imposed on the target language; see the bottom row of Figure 1. Interestingly, switching to structurally different L2s can sometimes reduce the language modelling perplexity of the L1: this could be due to regularisation induced by structural differences.




Typological differences


 Refer to caption 
Figure 2: (Full) perplexity and ML score across languages.


We discuss "typology" with a caveat: our experiments with GD only alter word order, which means that all our altered-structure experiments still have English morphology. As such, it is impossible to talk about non-English languages; only about non-English word-order tendencies, when induced in English. Having said that, when we measure performance variation across languages (Figure 2), our results are more or less what one would expect: performance is decent for relatively rigid word-order languages, and poorer for languages that have complex morphology.




Interestingly, SVO languages consistently tend to perform better than our three non-SVO languages (Basque, Hindi and Arabic); this could be due to VSO/SOV languages requiring morphology to disambiguate between adjacent nominals (Levshina, 2019). Another justification could also be that these are languages with a very different "default" word order to English; this would further motivate Ding et al.’s (2020) use of cross-lingually reordered position markers.



 Refer to caption 
Figure 3: Real-world results on XNLI. Models were pretrained on a large text corpus and finetuned on English MultiNLI.




Real-world results



While we conduct most of our analyses on our toy models, we also ran a series of experiments to verify that our results would hold with larger models. As such, we pre-trained full size BERT models (base, not large) for two epochs, on a corpus consisting of 8.5m, 9.3m and 800k sentences in English, German and Hindi respectively. We then fine-tuned these models for three epochs on (English) MultiNLI (Williams et al., 2018), and evaluated on held-out XNLI test sets for our three languages (Conneau et al., 2018); the process took approximately 4 days per model, on a single V100 GPU. We trained two models (seeds 0 and 42) per method, for three different positional encoding methods: a) absolute positional encodings, as these are used in the original BERT, b) sinusoidal encodings, as these were the original transformer encodings, and c) TUPE (absolute), as the most recent innovation. Our real-world results appear to validate our toy experiments: performance on English, the language the model was fine-tuned on, is highest with TUPE, while cross-lingual transfer suffers, both on German and to a lesser extent on Hindi.








5 Analyses



In an attempt to explain the significantly improved cross-lingual performance of absolute positional encodings, we tried to examine precisely what sort of encoding was being learnt. Part of the original motivation behind sinusoidal encodings was that they would allow for compositionality; for any fixed offset  k , there exists a linear transformation from  p_{pos}  to  p_{pos+k} , making it easier to learn to attend to relative offsets; the proof of this is in Appendix A.55
            5
            
            
            
          Vaswani et al. (2017) do not explicitly mention compositionality, but only generalization across positions for fixed offsets. Positional disentanglement is the flipside of compositionality, however Chaabouni et al. (2020).



 Refer to caption 
Figure 4: Dimensions 0, 4, 8 and 16 of learnt absolute and TUPE positional encodings over 32 positions for en \sim fi, seed 0.


We examined our absolute positional encodings to see whether or not they were being induced to learn some specific function. Figure 4 plots 4 dimensions of absolute and TUPE(a) positional encoding, for the en + [en \sim fi] model; each line represents a specific dimension of the encoding vectors generated for positions 0 to 31. Interestingly, it appears that absolute representations converge to waveforms that represent sinusoids somewhat, while neither of the untied experiments do so (cf. Appendix B).




We hypothesize that absolute representations converge to waveforms because of increased pressure for compositionality, being trained on structurally different languages. To test this, we quantify the extent to which the absolute, relative and untied encodings are compositiona
  - rev_ev_12cec2e8442c13c81e7428ea · wrk_0edb8902f296de40994fd7c3 · parsed_7bb5f3edf960555d5b6fd807 [24000, 32000): l in the sense that there is a linear transformation from  p_{pos}  to  p_{pos+k}  for different  k .



 Refer to caption 
Figure 5: Procrustes loss for absolute encodings and TUPE (seed 0); differences are statistically significant with  p<0.001  (Wilcoxon). The sinusoidal loss is  \approx  0.


To this end, we use Procrustes analysis Stegmann and Gomez (2002) to learn a linear transformation for each  k , based on the representations of  p_{pos}  and  p_{pos+k} . Specifically, we apply orthogonal Procrustes analyses (Schönemann, 1966), which avoid scaling and translation.




First, we minimise  \arg\min_{\mathrm{T}}||p_{pos}-\mathrm{T}p_{pos+k}||^{2} . Next, we apply  \mathrm{T}  to a different randomly selected  \mathit{pos^{\prime}} , i.e. we calculate  \mathcal{L}=||p_{pos^{\prime}}-\mathrm{T}p_{pos^{\prime}+k}||^{2} . The higher the final loss  \mathcal{L} , the less our encodings facilitate compositionality. In order to make learning  \mathrm{T}  simpler, rather than selecting representations for single positions  pos  and  pos^{\prime} , we select chunks of arbitrary size  C , and stack their positions into a matrix. Note that for sinusoidal representations, the loss is close to zero regardless of span.




The losses are plotted over a range of offsets for both absolute representations and for TUPE(a), in Figure 5; we include a control model trained on a monolingual corpus. Losses are averaged over 125 runs per offset, with random values of  \mathit{pos} ,  \mathit{pos^{\prime}}  and  C . While both forms of representation appear to be similar (and relatively non-sinusoidal) when trained on the monolingual corpus, introducing bilingualism leads to a clear difference between the two: absolute positional representations tend to be a lot closer to sinusoidal representations than untied ones do.
Note, also, that this gap is clearest for the (simpler) en + [en] experiment – this is unsurprising, as en + [en] is still perceived as bilingual due to the shifted vocabulary. The structural similarity between the two, however, makes it easier to build compositional representations by relying on offsets, as the model only needs to learn to represent one language, structurally speaking. We observe a similar gap when comparing pretrained BERT models: bert-base-multilingual-cased exhibits more sinusoidal representations over a range of offsets, when compared to bert-base-cased, although the gap is narrower than with our toy models.



 Refer to caption 
Figure 6: Word-position correlations for our Finnish-reordered model with random seed 0; words on the y- and positions on the x-axis.


Correlations in multilingual settings



A key motivation for eliminating word-position correlations, presented in (Ke et al., 2020), is the fact that these correlations are effectively zero, leading to no additional information for the model. Figure 6 captures word-position correlations from three of our trained models (with an additional model trained on a purely monolingual corpus); note that while these correlations are very close to zero for monolingual corpora, there is a visible "banding" phenomenon in the multilingual corpora, that only grows stronger when a different grammar is sampled. A similar banding phenomenon is visible when we compare multilingual and monolingual pre-trained BERT models (Appendix B), albeit with reduced magnitude. We hypothesize that the pressure for compositionality induces these correlations.



 Refer to caption 
Figure 7: Ablation experiments, averaged over languages (for perplexity and ML score). Procrustes losses calculated as in §5, for the en \sim fi model (seed 0).




Ablation studies



Finally, we ran a series of ablation experiments on absolute positional encodings to support the above analysis. Three of the experiments involved removing position-position correlations, position-word correlations, word-position correlations, and a fourth involved using separate parameters for word and position attention. Results are presented in Figure 7; we also include the median Procrustes loss. We note that the removal of both position-word correlations and word-position correlations has an effect on both perplexity and ML score. Interestingly, removing word-position correlations ( (p_{i}W^{Q})(w_{j}W^{K})^{\top}{} ) does not have the same effect as the inverse does: perplexity is lower than with position-word correlations removed, but so is the ML score, indicating a difference between the role played by position as a key, and as a query.






On relative representations



Given our previous assumptions about offsets aiding compositionality, why, then, do our relative representations - that explicitly calculate offsets - perform poorly in multilingual settings? We speculate that the reason relative encodings appear to hurt multilingual compression is that offset-specific bias terms sparsify the learning signal for (and thereby hinder the alignment of) disjoint vocabularies. In compensating for this, relative positional encodings sacrifice their compositionality. Relative representations aid compositionality by directly providing a bias term derived from the distance between a word pair. As shown above, absolute representations learn similar biases; however, being actively forced to learn such biases could encourage models to jointly learn alignment and compositionality.




Further, offset representations are also effectively "hard", i.e. derived from the hard distance between the two tokens. The interaction between  w_{i}  and  w_{j}  is not wholly mediated by the distance  i-j , however, this correlation is forced by the product term  (x_{i}W^{Q})(a_{ij})^{\top}{} . The term  (x_{i}W^{Q})(p_{j}W^{K})^{\top}{} , on the other hand, could effectively attend to multiple offsets.  p_{j}W^{K}  is fixed for position  j ; given the sinusoidal nature of  p , the product term could induce a "soft" positional representation with subspaces attending to different offsets66
              6
              
              
              
            Indeed, we find that  p_{j}W^{k}  is less invariant to Procrustes transformation than  p_{j}  is.; the relevant offset mix could then be indexed into by  x_{i}W^{Q} .








6 Discussion



The main contribution of our work is practical, namely showing that findings about positional encodings in the context of monolingual language models do not apply straightforwardly to multilingual language models. In answering why sinusoidal embeddings are superior to more recent alternatives in the multilingual setting, we also found the compositionality of positional encodings to be predictive of multilingual compression in such models. While relative positional encodings seem designed for compositionality, they prevent efficient alignment of multilingual vocabularies.




Sinha et al. (2021) show that word order matters little for monolingual language model pretraining, and that pretrained language models seem to rely mostly on higher-order word
co-occurrence statistics. Our work shows that this finding does not generalize to pretraining multilingual language models. In the multilingual setting, word order clearly matters, as also shown in previous work (Ke et al., 2020; Dufter and
Schütze, 2021), and compositional positional encodings seem to facilitate effective multilingual compression. This aligns with the observation that syntactic reordering à la Ding et al. (2020) is in some cases an effective way to encourage compositional cross-lingual representations.




In general, our results illustrate how methods developed for monolingual language models should not be blindly adopted when training multilingual models, which potentially require different architectures. Conversely, we would encourage future work on new positional encoding mechanisms for non-autoregressive models to also evaluate these mechanisms in multilingual settings.






7 Conclusion



Through a series of synthetic and real experiments with train
  - rev_ev_510be7d53bd262c0451ba65b · wrk_0edb8902f296de40994fd7c3 · parsed_7bb5f3edf960555d5b6fd807 [32000, 40000): ing multilingual language models, we showed that a) sinusoidal positional encodings perform better in multilingual settings than more recent alternatives (that have been shown to perform better in monolingual settings); b) this is likely because of an increased pressure for compositionality. We devised a method for quantifying the compositionality of positional encodings, and strengthened our results by also considering word-position correlations and ablation studies.






References



      
Artetxe et al. (2020)

Mikel Artetxe, Sebastian Ruder, and Dani Yogatama. 2020.


On the
Cross-lingual Transferability of Monolingual Representations.


In Proceedings of the 58th Annual Meeting of the
Association for Computational Linguistics, pages 4623–4637,
Online. Association for Computational Linguistics.



      
Chaabouni et al. (2020)

Rahma Chaabouni, Eugene Kharitonov, Diane Bouchacourt, Emmanuel Dupoux, and
Marco Baroni. 2020.


Compositionality and generalization in emergent languages.


In Proceedings of the 58th Annual Meeting of the Association
for Computational Linguistics, pages 4427–4442, Online. Association for
Computational Linguistics.



      
Conneau et al. (2018)

Alexis Conneau, Guillaume Lample, Ruty Rinott, Adina Williams, Samuel R.
Bowman, Holger Schwenk, and Veselin Stoyanov. 2018.


XNLI: Evaluating Cross-lingual Sentence Representations.


arXiv:1809.05053 [cs].



      
Devlin et al. (2019)

Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019.


BERT: Pre-training of Deep Bidirectional Transformers for
Language Understanding.


arXiv:1810.04805 [cs].



      
Ding et al. (2020)

Liang Ding, Longyue Wang, and Dacheng Tao. 2020.


Self-Attention with Cross-Lingual Position
Representation.


arXiv:2004.13310 [cs].



      
Dufter et al. (2021)

Philipp Dufter, Martin Schmitt, and Hinrich Schütze. 2021.


Position Information in Transformers: An Overview.


arXiv:2102.11090 [cs].



      
Dufter and
Schütze (2021)

Philipp Dufter and Hinrich Schütze. 2021.


Identifying Necessary Elements for BERT’s
Multilinguality.


arXiv:2005.00396 [cs].



      
He et al. (2021)

Pengcheng He, Xiaodong Liu, Jianfeng Gao, and Weizhu Chen. 2021.


DeBERTa: Decoding-enhanced BERT with Disentangled
Attention.


arXiv:2006.03654 [cs].



      
Huang et al. (2020)

Zhiheng Huang, Davis Liang, Peng Xu, and Bing Xiang. 2020.


Improve Transformer Models with Better Relative Position
Embeddings.


arXiv:2009.13658 [cs].



      
K et al. (2020)

Karthikeyan K, Zihan Wang, Stephen Mayhew, and Dan Roth. 2020.


Cross-Lingual Ability of Multilingual BERT: An Empirical
Study.


arXiv:1912.07840 [cs].



      
Ke et al. (2020)

Guolin Ke, Di He, and Tie-Yan Liu. 2020.


Rethinking Positional Encoding in Language Pre-training.


In International Conference on Learning
Representations.



      
Levshina (2019)

Natalia Levshina. 2019.


Token-based
typology and word order entropy: A study based on Universal
Dependencies.


Linguistic Typology, 23(3):533–572.



      
Liu et al. (2020a)

Danni Liu, Jan Niehues, James Cross, Francisco Guzmán, and Xian Li.
2020a.


Improving Zero-Shot Translation by Disentangling Positional
Information.


arXiv:2012.15127 [cs].



      
Liu et al. (2020b)

Zihan Liu, Genta Indra Winata, Samuel Cahyawijaya, Andrea Madotto, Zhaojiang
Lin, and Pascale Fung. 2020b.


On the Importance of Word Order Information in
Cross-lingual Sequence Labeling.


arXiv:2001.11164 [cs].



      
Pires et al. (2019)

Telmo Pires, Eva Schlinger, and Dan Garrette. 2019.


How Multilingual is
Multilingual BERT?


In Proceedings of the 57th Annual Meeting of the
Association for Computational Linguistics, pages 4996–5001,
Florence, Italy. Association for Computational Linguistics.



      
Salazar et al. (2020)

Julian Salazar, Davis Liang, Toan Q. Nguyen, and Katrin Kirchhoff. 2020.


Masked
language model scoring.


Proceedings of the 58th Annual Meeting of the Association for
Computational Linguistics.



      
Schönemann (1966)

Peter H Schönemann. 1966.


A generalized solution of the orthogonal procrustes problem.


Psychometrika, 31(1):1–10.



      
Shaw et al. (2018)

Peter Shaw, Jakob Uszkoreit, and Ashish Vaswani. 2018.


Self-Attention with Relative Position Representations.


arXiv:1803.02155 [cs].



      
Sinha et al. (2021)

Koustuv Sinha, Robin Jia, Dieuwke Hupkes, Joelle Pineau, Adina Williams, and
Douwe Kiela. 2021.


Masked Language Modeling and the Distributional Hypothesis:
Order Word Matters Pre-training for Little.


arXiv:2104.06644 [cs].



      
Stegmann and Gomez (2002)

Mikkel B. Stegmann and David Delgado Gomez. 2002.


A brief introduction to statistical shape analysis.


Informatics and Mathematical Modelling, Technical University of
Denmark, DTU.



      
Vaswani et al. (2017)

Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,
Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017.


Attention Is All You
Need.


arXiv:1706.03762 [cs].


ArXiv: 1706.03762.



      
Wang and Cho (2019)

Alex Wang and Kyunghyun Cho. 2019.


Bert has a mouth, and it
must speak: Bert as a markov random field language model.



      
Wang et al. (2021)

Benyou Wang, Lifeng Shang, Christina Lioma, Xin Jiang, Hao Yang, Qun Liu, and
Jakob Grue Simonsen. 2021.


ON POSITION EMBEDDINGS IN BERT.


page 21.



      
Wang and Eisner (2016)

Dingquan Wang and Jason Eisner. 2016.


The Galactic
Dependencies Treebanks: Getting More Data by Synthesizing New
Languages.


Transactions of the Association for Computational Linguistics,
4:491–505.



      
Wang et al. (2019)

Xing Wang, Zhaopeng Tu, Longyue Wang, and Shuming Shi. 2019.


Self-Attention with Structural Position Representations.


arXiv:1909.00383 [cs].



      
Williams et al. (2018)

Adina Williams, Nikita Nangia, and Samuel Bowman. 2018.


A Broad-Coverage
Challenge Corpus for Sentence Understanding through Inference.


In Proceedings of the 2018 Conference of the North
American Chapter of the Association for Computational Linguistics:
Human Language Technologies, Volume 1 (Long Papers), pages
1112–1122, New Orleans, Louisiana. Association for Computational
Linguistics.



      
Wolf et al. (2020)

Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue,
Anthony Moi, Pierric Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe
Davison, Sam Shleifer, Patrick von Platen, Clara Ma, Yacine Jernite, Julien
Plu, Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin Lhoest,
and Alexander M. Rush. 2020.


Transformers: State-of-the-art natural language processing.


In Proceedings of the 2020 Conference on Empirical Methods in
Natural Language Processing: System Demonstrations, pages 38–45, Online.
Association for Computational Linguistics.



      
Wu and Dredze (2019)

Shijie Wu and Mark Dredze. 2019.


Beto, Bentz,
Becas: The Surprising Cross-Lingual Effectiveness of BERT.


In Proceedings of the 2019 Conference on Empirical
Methods in Natural Language Processing and the 9th International
Joint Conference on Natural Language Processing
(EMNLP-IJCNLP), pages 833–844, Hong Kong, China. Association for
Computational Linguistics.



    






Appendix A Proof of linear transformability



Let




	
 \begin{bmatrix}\sin(\omega{}t)\\
\cos(\omega{}t)\end{bmatrix} 	
	


represent a sine/cosine pair, characterised by position  t . Let




	
 \mathrm{R}_{k}=\begin{bmatrix}\cos(\omega{}k)&\sin(\omega{}k)\\
-\sin(\omega{}k)&\cos(\omega{}k)\end{bmatrix} 	
	


be a rotation matrix for angle  \omega{}k . We then have:







	
 \displaystyle R\begin{bmatrix}\sin(\omega{}t)\\
\cos(\omega{}t)\end{bmatrix} 	
 \displaystyle=\begin{bmatrix}\cos(\omega{}k)&\sin(\omega{}k)\\
-\sin(\omega{}k)&\cos(\omega{}k)\end{bmatrix}\cdot\begin{bmatrix}\sin(\omega{}t)\\
\cos(\omega{}t)\end{bmatrix} 	
	


	
	
 \displaystyle=\begin{bmatrix}\sin(\omega{}k)\cos(\omega{}t)+\cos(\omega{}k)\sin(\omega{}t)\\
\cos(\omega{}k)\cos(\omega{}t)-\
  - rev_ev_3d9cfaa1544100d94419d42a · wrk_2d5fe7ecb0113cdea68e7875 · parsed_a704798e00d42f964dcb85f8 [0, 8000): 
PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks



Molka Trabelsi, Rafik Zayani

Affiliation: Univ Rennes, CNRS, IETR, UMR 6164, F-35000 Rennes, France

{molka.trabelsi, rafik.zayani}@univ-rennes.fr



Abstract

    
Task-oriented semantic communication (SemCom) empowered by multimodal large
language models (MLLMs) has recently emerged as a promising paradigm for
efficiently transmitting multimodal information, yet transmitting token
embeddings over OFDM channels faces critical challenges due to hardware
impairments, particularly the high peak-to-average power ratio (PAPR) that
severely degrades energy efficiency under nonlinear power amplifiers.

    
In this paper, we propose a novel PAPR-aware task-oriented multimodal token transmission framework. Specifically, we propose MAPS (Multimodal AI-driven PAPR-aware Token Transmission) scheme for energy-efficient multiuser wireless communications. The key challenge is to jointly ensure inter-modal consistency, task-relevant token transmission, and PAPR reduction. To address this, we adopt a two-stage training strategy that integrates joint cross-modal alignment and PAPR reduction, followed by task-oriented fine-tuning.
MAPS transmits multimodal token embeddings over an OFDM channel under a realistic Modified Rapp power amplifier. Specifically, we incorporate a trainable linear projection in the text branch for effective gradient propagation, design a balanced multimodal PAPR loss with variance-based equalization across users, and anchor the reconstruction loss to a fixed semantic target to preserve cross-modal alignment.
Simulation results show that MAPS achieves balanced PAPR reduction across all modalities while maintaining strong inter-modal consistency. Under power amplifier nonlinearity, MAPS outperforms baseline schemes in both audio-visual question answering (AVQA) accuracy ( 64.5\%  gain) and task-oriented energy efficiency ( 64.4\%  gain) at an input back-off (IBO) of 3 dB, highlighting its effectiveness for energy-efficient multimodal semantic communication.

  



Index Terms: 
semantic communication, PAPR reduction, multimodal task-oriented communication, MLLMs, power amplifier, OFDM, 6G




I Introduction



Semantic communication has emerged as a key paradigm for 6G networks,
shifting the transmission objective from bit-level fidelity to
task-oriented meaning delivery [1].
Token-based communication (TokCom) is an emerging paradigm inspired
by recent advances in generative foundation models and Multimodal
Large Language Models (MLLMs), in which tokens serve as the fundamental
communication units carrying rich multimodal semantic information,
enabling efficient transformer-based processing at both the
transmitter and the receiver. Several works have explored this
direction: TokCom-MLMs [2] proposes a multimodal token
transmission framework combining cross-modal alignment and
task-oriented fine-tuning; GenSemCom [3] develops
semantic-aware power allocation for generative MLMs; and
VQ-VAE [4] explores discrete token representations with
importance-aware OFDM transmission. Critically, to the best of our knowledge, no existing work in the
open literature accounts for hardware impairments, and particularly
PA nonlinearity, in the context of multimodal token-based semantic
communication systems.




In this paper, we propose MAPS, a new PAPR-aware task-oriented multimodal
token transmission framework for energy-efficient multiuser wireless
communications over OFDM channels under a practical Modified Rapp power
amplifier [5]. The contributions of this paper are summarized as
follows:



 Refer to caption 
Fig. 1: MAPS system architecture. Stage 1:
joint PAPR reduction and cross-modal alignment. Stage 2: task-oriented fine-tuning via LoRA.
Left: multiuser transmitter side with per-modality encoders,
projections, and Tx modules. Right: BS receiver side with
Rx modules, token receivers, and foundation model on the
edge server.



• 

To enhance the energy efficiency of task-oriented token
transmission while preserving effective multimodal information
exploitation, we propose a PAPR-aware two-stage training algorithm
consisting of a joint PAPR reduction and cross-modal alignment
stage, followed by task-oriented fine-tuning. A joint PAPR
reduction and contrastive split fine-tuning strategy is first
employed to project heterogeneous modalities into a unified
feature space while simultaneously reducing the PAPR of OFDM
signals across users.




• 

Ensuring cross-modal alignment while simultaneously reducing
the PAPR of the associated OFDM transmitted signals is highly
non-trivial. In particular, introducing a PAPR reduction objective,
especially in the presence of a trainable text projection, creates
a moving reconstruction target that can destabilize cross-modal
alignment. To address this challenge, we propose anchoring the
reconstruction loss to a frozen embedding output, thereby decoupling
PAPR optimization from the alignment process.




• 

Naïvely combining cross-modal alignment with PAPR reduction
leads to uneven optimization across modalities, as stronger alignment
gradients, particularly in the image branch, tend to resist PAPR
reduction. To address this imbalance, we propose a balanced
multimodal PAPR reduction strategy that incorporates an
inter-modality variance regularization term that automatically
equalizes gradient contributions across all modalities, ensuring
uniform PAPR reduction while preserving effective cross-modal
alignment.




• 

We introduce a task-oriented energy efficiency metric tailored
to PAPR-aware multimodal token transmission. Numerical results show
up to  65.5\%  gain in task-oriented energy efficiency under PA
nonlinearity and AWGN at low IBO, highlighting its effectiveness
for energy-efficient multimodal semantic communication.








The rest of this paper is organized as follows: Section II
presents the system model, Section III describes the proposed method,
Section IV reports the results, and Section V
concludes the paper.




Notation. Scalars  x , vectors  \mathbf{x} ,
matrices  \mathbf{X} .






II System Model



As shown in Fig. 1, we consider a multiuser
wireless network consisting of  M  user devices and a base station
(BS) equipped with an edge server. The network handles  M 
data modalities, and each device processes one modality.
For notational simplicity, we define the set
 \mathcal{M}=\mathcal{M}^{\prime}\cup\{T\}  to index devices and
their corresponding modalities, where
 \mathcal{M}^{\prime}=\{1,2,\ldots,M-1\}  denotes the non-text
modalities and  T  denotes the text modality. Token
transmitters at the devices extract token embeddings from
raw data, modulate and transmit them over the wireless
channels. The received signal is processed at the BS by
a token receiver to recover token embeddings, which are then
concatenated and forwarded to the foundation model deployed
on the edge server for multimodal fusion and downstream
task execution.




II-A Transmitter



II-A1 Token Transmitter



For text data  \mathbf{X}_{T} , the text encoder
 \mathcal{E}_{T}(\cdot)  produces a token embedding sequence as




	
 \mathbf{E}_{T}=\mathcal{E}_{T}(\mathbf{X}_{T}),\quad\mathbf{E}_{T}\in\mathbb{R}^{s_{T}\times d_{T}}, 	
	
(1)	


where  s_{T}  is the sequence length and  d_{T}  is the token
dimension. For data  \mathbf{X}_{m}  of non-text modality
 m\in\mathcal{M}^{\prime} , the corresponding encoder produces




	
 \mathbf{E}_{m}=\mathcal{E}_{m}(\mathbf{X}_{m}),\quad\mathbf{E}_{m}\in\mathbb{R}^{\hat{s}_{m}\times d_{m}}, 	
	
(2)	


where  \hat{s}_{m}  and  d_{m}  are the raw sequence length and
feature dimension. Non-textual encoders typically produce
sequences of excessively long length  \hat{s}_{m} , which would
incur substantial bandwidth and latency overhead if transmitted
directly. To reduce the sequence length while retaining essential temporal patterns,
we apply a sliding-window pooling approach:  \mathbf{E}_{m}  is divided in
  - rev_ev_01fea85693f4d882b5eb3a59 · wrk_2d5fe7ecb0113cdea68e7875 · parsed_a704798e00d42f964dcb85f8 [8000, 16000): to
 s_{m}  consecutive token sets and a pooling operation compresses each set
into a single token. Specifically,  S_{m}(\cdot)  applies a non-overlapping
sliding window of size  \lceil\hat{s}_{m}/s_{m}\rceil  with mean pooling
per window to produce a compressed sequence of length  s_{m} . The compressed sequence is then mapped to
dimension  d_{T}  via a fully connected layer  F_{m}(\cdot)  giving




	
 \mathbf{Y}_{m}=F_{m}(S_{m}(\mathbf{E}_{m})),\quad\forall m\in\mathcal{M}^{\prime}, 	
	
(3)	


where  S_{m}(\cdot)  is the sliding-window pooling module and
 \mathbf{Y}_{m}\in\mathbb{R}^{s_{m}\times d_{T}} .




All encoders  \mathcal{E}_{m}(\cdot)  are pretrained and kept
frozen throughout training. For the text branch, this freezing blocks gradient propagation from the PAPR loss back to the text embeddings. To address this, we introduce a trainable linear
projection  P_{T}(\cdot)  between the frozen encoder output
and the OFDM modulator as




	
 \mathbf{Y}_{T}=P_{T}(\mathbf{E}_{T}), 	
	
(4)	


where  \mathbf{Y}_{T}\in\mathbb{R}^{s_{T}\times d_{T}}  are the
projected text token embeddings fed to the Tx module. The
design and training of this projection are detailed in
Section III.






II-A2 Tx Module : OFDM modulator and PA


 Refer to caption 
Fig. 2: Per-modality Tx Module: token embeddings are
converted to complex symbols (R2C), OFDM-modulated (IFFT),
augmented with a cyclic prefix (Add CP), and passed through
the power amplifier (PA) to produce the transmitted signal
 s_{m}(n) .


As shown in Fig. 2, all token embeddings  \mathbf{Y}_{m}  ( \forall m\in\mathcal{M}^{\prime} ) are reshaped
and modulated to complex-valued signals, giving




	
 \boldsymbol{y}_{m}=C_{m}(\mathbf{Y}_{m}),\quad\forall m\in\mathcal{M}, 	
	
(5)	


where  C_{m}(\cdot)  performs R2C conversion, IFFT of size
 N_{\mathrm{FFT}} , reshape and CP insertion of length
 N_{\mathrm{cp}} . To avoid inter-modal interference, the
 N_{\mathrm{FFT}}  subcarriers are partitioned into
 |\mathcal{M}|  dedicated frequency bands as illustrated in
Fig. 3, each of size  N_{m}  subcarriers,
separated by guard bands of  N_{g}  null subcarriers. This
orthogonal allocation ensures interference-free transmission
across modalities.




 N_{T}  N_{1}  \cdots  N_{M-1}  GB  GB  GB  N_{\mathrm{FFT}}  subcarriers f 


Fig. 3: Subcarrier allocation:  N_{\mathrm{FFT}}  subcarriers partitioned into modality-specific bands separated by guard bands.




II-A3 Power Amplifier



The PA implements AM/AM (amplitude-to-amplitude) and AM/PM
(amplitude-to-phase) distortions according to the Modified
Rapp model [5]. For input  y_{m}(n)=a_{0}(n)\,e^{j\theta(n)} ,
where  a_{0}(n)  is the instantaneous amplitude and  \theta(n) 
is the phase and  n=0,...,N_{FFT}-1 . The PA output per modality is




	
 s_{m}(n)=\mathrm{PA}(y_{m}(n))=A(\alpha a_{0}(n))\,e^{j(\theta(n)+\phi(\alpha a_{0}(n)))}. 	
	
(6)	


The factor  \alpha  is a multiplicative scaling coefficient
applied at the PA input to operate at a specified IBO level.
In this work, all IBO values are expressed in dB relative to
the back-off from the saturation point, defined as the
operating point where the output power reaches saturation in
an equivalent linear amplifier. To ensure that the transmitted
signal  y_{m}(n)  meets a target IBO level, the scaling factor
is given by:




	
 \alpha=\sqrt{\frac{P_{\mathrm{sat}}}{10^{\mathrm{IBO}/10}\,P_{t}}}, 	
	
(7)	


where  P_{\mathrm{sat}}  is the input saturation power and  P_{t}  is the average input power. The IBO is
defined as
 \mathrm{IBO}=10\log_{10}(P_{\mathrm{sat}}/P_{\mathrm{in}})  dB
and is swept at evaluation. The AM/AM and AM/PM [5] responses are




	
 A(a_{0}(n))=\frac{G\,a_{0}(n)}{\left(1+\left|\frac{G\,a_{0}(n)}{A_{\mathrm{sat}}}\right|^{2p}\right)^{1/(2p)}}, 	
	
(8)	





	
 \phi(a_{0}(n))=\frac{A_{\phi}\,a_{0}(n)^{q}}{1+(a_{0}(n)/B_{\phi})^{q}}. 	
	
(9)	


where  G  is the small-signal gain,  A_{\mathrm{sat}}  is the
saturation amplitude,  p  is the AM/AM smoothness parameter,
and  A_{\phi} ,  B_{\phi} ,  q  are the AM/PM parameters.
During training, the PA is disabled, and the composite
received signal at the BS via the wireless channel is given by




	
 r(n)=\sum_{m\in\mathcal{M}}h_{m}s_{m}(n)+w(n),\forall n=0,...,N_{FFT}-1, 	
	
(10)	


where  h_{m}  is the channel coefficient and  w(n)  is the additive noise
sample at time index  n , which follows a circularly symmetric complex
Gaussian distribution  \mathcal{CN}(0,\sigma^{2}) , with zero mean and
variance  \sigma^{2} .








II-B Receiver



II-B1 Rx module: OFDM Demodulation


 Refer to caption 
Fig. 4: Rx Module: the received signal
 \boldsymbol{r}  is processed by CP removal, FFT, C2R and reshaped to recover the modality-specific received signals  \tilde{\mathbf{Y}}_{m}\forall m\in\mathcal{M} .


At the BS (Fig. 4), the received signal  \boldsymbol{r}  is demodulated and reshaped back into token space giving each modality-specific tokens as




	
 \tilde{\mathbf{Y}}_{m}=C_{m}^{-1}(\boldsymbol{r}),\quad\forall m\in\mathcal{M}, 	
	
(11)	


where  \tilde{\mathbf{Y}}_{m}\in\mathbb{R}^{s_{m}\times d_{T}}  and  C_{m}^{-1}(\cdot)  performs CP removal, FFT, C2R and reshape as shown in Fig. 4.






II-B2 Token Receiver



A two-layer MLP token receiver  G_{m}(\cdot)  with ReLU
activation refines the demodulated embeddings




	
 \mathbf{Y}^{\prime}_{m}=G_{m}(\tilde{\mathbf{Y}}_{m}),\quad\forall m\in\mathcal{M}, 	
	
(12)	


where  \mathbf{Y}^{\prime}_{m}\in\mathbb{R}^{s_{m}\times d_{T}} .




The recovered embeddings from all modalities are concatenated
and forwarded to the foundation model, which gives the task output as




	
 O=\mathcal{W}\bigl(U({\mathbf{Y}^{\prime}}_{1},\ldots,{\mathbf{Y}^{\prime}}_{M-1},{\mathbf{Y}^{\prime}}_{T})\bigr), 	
	
(13)	


where  U(\cdot)  is the concatenation module,
 \mathcal{W}(\cdot)  is the foundation model on the edge
server, and  O  is the task output.








II-C Performance Evaluation Metrics



We evaluate system performance using three complementary
metrics. The PAPR of modality  m  is defined as




	
 \mathrm{PAPR}_{m}=\frac{\max_{n}|y_{m}(n)|^{2}}{\mathbb{E}[|y_{m}(n)|^{2}]}, 	
	
(14)	


expressed in dB as  10\log_{10}(\mathrm{PAPR}_{m})  where  y_{m}(n)  denotes the  n -th entry of  \boldsymbol{y}_{m} 
in (5),  \forall m\in\mathcal{M} . The
complementary cumulative distribution function (CCDF) of
the PAPR, defined as  \mathrm{Pr}(\mathrm{PAPR}_{m}>\gamma_{0}) ,
characterizes the probability that the instantaneous PAPR
exceeds a given threshold  \gamma_{0} , and is used to evaluate
PAPR reduction across modalities.




Task performance is assessed via audio-visual question
answering (AVQA) accuracy  A(\mathrm{IBO}) , measured on
the test set under PA nonlinearity at a given IBO level. For a predicted word  \hat{o}_{i}  and the corresponding ground-truth word  o_{i} , the accuracy is computed as




	
 A(\mathrm{IBO})=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\{\hat{o}_{i}=o_{i}\}, 	
	
(15)	


where  N  denotes the total number of test samples and  \mathbf{1}\{\cdot\}  be the indicator function.




The task-oriented energy efficiency is defined as




	
 \mathrm{EE}_{\mathrm{TO}}=\frac{D_{\mathrm{avg}}\cdot A(\mathrm{IBO})}{P_{\mathrm{tot}}(\mathrm{IBO})}, 	
	
(16)	


where  D_{\mathrm{avg}}  is the average query throughput in queries
per second and  P_{tot}  is the total power consumed, which can be defined as




	
 P_{\mathrm{tot}}=\frac{A_{\mathrm{sat}}^{2}\sqrt{10^{\mathrm{IBO}/10}}}{\eta_{\max}}+P_{0}+\varepsilon R, 	
	
(17)	


where  \eta_{\max}  is the maximum PA efficiency, so that
 A_{\mathrm{sat}}^{2}\sqrt{10^{\mathrm{IBO}/10}}/\eta_{\max} 
represents the PA power consumption at a given IBO level,
 P_{0}  is the baseband and RF circuit power,  \varepsilon  is the
processing cost per bit, and  R  is the sum data rate, so that
 \varepsilon R  accounts for the digital processing power.








III Two-stage training based PAPR-aware multimodal task-oriented token transmission



III-A Training Overview

  - rev_ev_41b51cee47d9aae401f2d3a1 · wrk_2d5fe7ecb0113cdea68e7875 · parsed_a704798e00d42f964dcb85f8 [16000, 24000): 


MAPS follows the two-stage training protocol of [2],
extended to incorporate hardware impairment awareness through
PAPR-aware optimization.




In Stage 1, the system jointly learns cross-modal alignment
and waveform shaping under physical constraints. The goal is to map
all modalities into a shared semantic space while simultaneously
reducing the PAPR of the OFDM modulated signals.




In Stage 2, the aligned representations are fine-tuned for
the downstream AVQA task. The two stages are decoupled to preserve
semantic consistency while enabling efficient task adaptation.




The PA is disabled during training and applied
only at inference time.






III-B Stage 1: Joint PAPR Reduction and Cross-Modal Alignment



Stage 1 optimizes semantic alignment and PAPR reduction jointly.
Cross-modal alignment ensures that token embeddings from different
modalities lie in a shared feature space, while PAPR reduction
shapes the modulated signals to be hardware friendly.




Alignment is enforced through a combination of reconstruction and
contrastive objectives. For each modality  m\in\mathcal{M}^{\prime} , a
pooled representation  a_{m}  is extracted and aligned with the text
representation  a_{T}  using




	
 \mathcal{L}_{\mathrm{CON}}^{m}=-\log\frac{\exp(\mathrm{sim}(a_{m},a_{T})/\tau)}{\sum_{k=1}^{K}\exp(\mathrm{sim}(a_{k},a_{T})/\tau)},\quad\forall m\in\mathcal{M}^{\prime}, 	
	
(18)	


where  \mathrm{sim}(\cdot,\cdot)  denotes cosine similarity,  \tau  is
a temperature parameter, and  K  is the batch size.




To enable PAPR optimization on the text modality, we introduce a
trainable projection between the frozen text encoder output and the OFDM modulator.
This projection provides a gradient path while preserving the
semantic structure of the embeddings.




To ensure consistent PAPR reduction across modalities, we define a
balanced multimodal PAPR loss




	
 \mathcal{L}_{\mathrm{PAPR}}=\alpha_{1}\,\bar{\rho}+\alpha_{2}\,\rho_{\max}+\alpha_{3}\,\mathrm{Var}(\rho_{m})+\alpha_{4}\,\rho_{\mathrm{img}}, 	
	
(19)	


where  \alpha_{1},\alpha_{2},\alpha_{3},\alpha_{4}\geq 0  are non-negative
weighting coefficients controlling the relative importance of the mean
PAPR, worst-case PAPR, inter-modality variance, and image-branch pressure
terms, respectively,  \rho_{m}=\max_{n}|y_{m}(n)|^{2}/\mathbb{E}[|y_{m}(n)|^{2}] 
denotes the PAPR of modality  m  in linear scale,
 \bar{\rho}=\frac{1}{|\mathcal{M}|}\sum_{m\in\mathcal{M}}\rho_{m} 
is the mean PAPR across modalities driving global reduction,
 \rho_{\max}=\max_{m\in\mathcal{M}}\rho_{m}  targets the
worst-case modality at each step,
 \mathrm{Var}(\rho_{m})=\mathbb{E}[(\rho_{m}-\bar{\rho})^{2}] 
penalizes inter-modality imbalance by automatically increasing
gradient pressure on lagging branches, and  \rho_{\mathrm{img}} 
applies dedicated constant pressure on the image branch to
compensate for its strong alignment gradients that would
otherwise resist PAPR reduction.




Therefore, the overall Stage-1 loss is




	
 \mathcal{L}=\mathcal{L}_{\mathrm{MSE}}+\mathcal{L}_{\mathrm{CON}}+\lambda\,\mathcal{L}_{\mathrm{PAPR}}, 	
	
(20)	


where normalization ensures stable joint optimization.




Finally, to stabilize alignment, the reconstruction loss is anchored
to the text encoder output:




	
 \mathcal{L}_{\mathrm{MSE}}=\bigl\|\mathbf{E}_{\text{text}}^{\mathrm{raw}}-\hat{\mathbf{E}}_{\text{text,rx}}\bigr\|^{2} 	
	
(21)	


where  \mathbf{E}_{\text{text}}^{\mathrm{raw}}  remains fixed during
training. This prevents the alignment target from drifting and
ensures stable optimization despite the presence of trainable
projection layers.




During this stage, only the projection layers are trained, while
the modality encoders and the foundation model remain frozen.






III-C Stage 2: Task-Oriented Fine-Tuning



After cross-modal alignment, the system is fine-tuned for the
downstream AVQA task. The received token embeddings are
concatenated and forwarded to the foundation model deployed at the edge server, as given in (13).




We adopt parameter-efficient fine-tuning using LoRA [9].
Given a pretrained model  \mathbf{W}_{0} , we introduce a low-rank adaptation




	
 \Delta\mathbf{W}=\mathbf{B}\mathbf{A}^{\top}, 	
	
(22)	


yielding the adapted model




	
 \mathbf{W}=\mathbf{W}_{0}+\Delta\mathbf{W}. 	
	
(23)	





The system is optimized using a task-specific loss




	
 \mathcal{L}_{\mathrm{TSK}}=\ell(\hat{\mathbf{Y}};\mathbf{W}_{0},\Delta\mathbf{W}), 	
	
(24)	


where  \ell(\cdot)  denotes the cross-entropy loss.




During Stage 2, all Stage-1 components are frozen, and only the
LoRA parameters are updated, preserving the learned semantic
alignment while enabling efficient task adaptation.








IV Simulations Results



IV-A Scenario Setup



In the simulations, we consider a multimodal task-oriented
token transmission framework for MLLM-based multiuser
communication involving textual, audio, and visual modalities.
All user devices transmit with power  P_{t} , which is
directly related to the modality-specific IBO. The foundation model used is
Qwen2.5-1.5B [6] equipped with a low-rank adaptation
(LoRA) module of rank  r=4 , deployed at the edge server.




For modality-specific encoding, we adopt the Qwen2.5 text
encoder for textual data, ViViT-B/16 \times 2 [8]
for visual inputs, and the Audio Spectrogram Transformer
(AST) [7] fine-tuned on AudioSet for audio. All
encoders are frozen throughout training. The trainable
components are the MAPS-Text projection, the image and audio
transmitter projections, and the token receivers. It is worth
noting that our focus is on the joint design of PAPR reduction
and cross-modal alignment. Therefore, we adopt the power
allocation strategy from [2], which ensures efficient
token transmission while allowing us to isolate and evaluate
the impact of the proposed framework.




Stage 1 is trained on the VALOR dataset [10] for
joint cross-modal alignment and PAPR reduction. Stage 2 is
fine-tuned on the MUSIC-AVQA dataset [11] for
the AVQA task, and evaluation is performed on the MUSIC-AVQA
test set. All results are reported under PA nonlinearity at
SNR = 12 dB and AWGN channel unless otherwise stated. The baseline is a
Stage-2 fine-tuned model without PAPR-aware training, using
the same channel and PA configuration. System parameters are
listed in Table I.




TABLE I: System Parameters and Training Configurations



Parameter	
Symbol	
Value	


OFDM modulation	


FFT size / BW	
 N_{\mathrm{FFT}}/B_{m} 	
 2448/N_{m}\times 15\text{ kHz} 	


Guard band / CP	
 N_{g}/\rho 	
 3/7\% 	


Training SNR	
 \gamma 	
 12\text{ dB} 	


PA Model (Modified Rapp) [5]	


 A_{\mathrm{sat}}/G/p/q 	
—	
 1.9/16/1.1/4.0 	


Max PA efficiency	
 \eta_{\max} 	
 0.785 	


Model & Training	


Token dim / Text / Image&Audio	
 d_{T}/s_{T}/s_{m} 	
 1536/32/128 	


Stage-1 / Stage-2 iter	
—	
 1000/300 	


Batch / LR	
—	
 32/10^{-4} 	


Temp. / PAPR weight	
 \tau/\lambda 	
 0.07/5 	







IV-B Stage-1 Training Convergence


 Refer to caption 
Fig. 5: Stage-1 training curves. Left: alignment loss
components — MSE (21), audio and image
contrastive losses from (20). Right: mean
PAPR evolution and cumulative reduction of
 \mathcal{L}_{\mathrm{PAPR}}  (19).


Fig. 5 shows the Stage-1 training dynamics.
The alignment losses converge smoothly throughout training:
the audio contrastive loss decreases from  3.47  to  2.22 
and the image contrastive loss from  3.47  to  2.83 , while
the MSE loss remains near zero, confirming that the fixed
anchor (21) keeps the reconstruction target stable.
Simultaneously, the mean PAPR across modalities drops from  9.09  dB to
approximately  6.0  dB, with the cumulative reduction
reaching  3.1  dB by iteration 1,000. These curves confirm
that PAPR reduction and cross-modal alignment converge
simultaneously without interfering with each other.






IV-C PAPR Reduction


 Refer to caption 
Fig. 6: Stage 2 PAPR reduction across modalities (Image and Audio).


Fig. 6 presents the PAPR comple
  - rev_ev_08b923a8008a53d5c3385e54 · wrk_2d5fe7ecb0113cdea68e7875 · parsed_a704798e00d42f964dcb85f8 [24000, 29741): mentary
cumulative distribution function (CCDF) measured on the
test set after Stage-2 training. MAPS achieves a mean PAPR reduction of 2.62 dB and 1.80 dB for, respectively, audio and image-related OFDM signals, at CCDF of  10^{-2} .






IV-D Accuracy under PA Nonlinearity


 Refer to caption 
Fig. 7: AVQA accuracy vs. IBO (SNR = 12 dB,
measured after Stage-2).


Fig. 7 presents AVQA accuracy as a function
of IBO from 1 to 16 dB. MAPS outperforms the baseline
at every tested IBO value. The gain reaches  64.5\% 
at IBO = 3 dB, where the PA operates near the saturation, leading to high power efficiency and then high global system energy efficiency. The gain decreases as IBO increases and the MAPS performance approaches the baseline with ideal PA, but remains positive
across the full range, confirming that PAPR-aware
Stage-1 training translates directly into improved task
accuracy under realistic PA operating conditions.






IV-E SNR Robustness


 Refer to caption 
Fig. 8: AVQA accuracy vs. SNR.


Fig. 8 reports accuracy versus SNR at fixed
IBO = 3 dB and IBO = 6 dB. MAPS consistently
outperforms the baseline across the full SNR range from
0 to 15 dB at both operating points. At the training
SNR of 12 dB, MAPS achieves
 31.7\%  at IBO = 3 dB versus  18.8\%  for the
baseline, a gain of 68.31%. The consistent advantage
across all SNR values confirms that the benefits of
PAPR-aware training are not limited to a specific channel
condition.






IV-F Task-Oriented Energy Efficiency


 Refer to caption 
Fig. 9: Task-oriented energy efficiency
 \mathrm{EE}_{\mathrm{TO}}  vs. IBO
(SNR = 12 dB, measured after Stage-2).


Fig. 9 reports the task-oriented energy
efficiency  \mathrm{EE}_{\mathrm{TO}}  defined
in (16). MAPS achieves higher energy efficiency
than the baseline at every tested IBO value. The gain is
largest at low IBO, where both accuracy improvement and
power savings combine: at IBO = 3 dB, MAPS achieves
 5.46  q/J versus  3.32  q/J for the baseline, a gain
of  64.4\% . As IBO increases and the PA becomes more
linear, the gap narrows but remains consistently positive,
reaching  37.5\%  at IBO = 16 dB. Simulation results
demonstrate that PAPR-aware training improves task-oriented
energy efficiency across the full range of PA operating
points, making MAPS well-suited for deployment in
energy-constrained wireless systems.








V Conclusion



This paper presented MAPS, a PAPR-aware multimodal token transmission framework that extends TokCom-MLMs to account for per-modality power amplifier nonlinearity. The proposed two-stage training strategy jointly optimizes PAPR reduction and cross-modal alignment: (1) an inter-modality variance regularization term automatically equalizes gradient contributions across modalities, while anchoring the reconstruction loss to a frozen embedding output decouples waveform shaping from semantic alignment. (2) Simulation results on MUSIC-AVQA demonstrate PAPR reductions of  2  dB and  1.8  dB for audio- and image-related OFDM signals at a CCDF of  10^{-2} , a  64.5\%  accuracy gain, and about  64.4\%  improvement in task-oriented energy efficiency at IBO = 3 dB. By shifting PAPR control from circuit design to the learned embedding space, MAPS opens a path toward practical wireless transmission of semantic representations where energy efficiency and semantic fidelity are jointly optimized. Future works will explore advanced resource allocation strategies associated with multi-path and multiple-input multiple-output (MIMO) fading channels, asynchronism between users, and distributed edge AI servers orchestration.






Acknowledgment



This work was supported by the French State via the French National Research Agency (ANR) under the France 2030 program: RIS3 (ANR-23-CMAS-0023) and NEXCOM (ANR-25-PEFT-0004).






References



      
[1]

H. Xie, Z. Qin, G. Y. Li, and B.-H. Juang,
“Deep learning enabled semantic communication systems,”
IEEE Trans. Signal Process., vol. 69, pp. 2663–2675, 2021.



      
[2]

J. Zhang, W. Ni, P. Wang, and D. Wang,
“Task-oriented multimodal token transmission in
resource-constrained multiuser networks,”
arXiv preprint arXiv:2505.07841, 2025.



      
[3]

C. Xu, M. Boloursaz Mashhadi, Y. Ma, R. Tafazolli, and J. Wang,
“Generative semantic communications with foundation models:
Perception-error analysis and semantic-aware power allocation,”
IEEE J. Sel. Areas Commun., vol. 43, no. 7, pp. 2493–2505, Jul. 2025.



      
[4]

M. Lyu et al.,
“VQ-VAE based digital semantic communication with
importance-aware OFDM transmission,”
arXiv preprint arXiv:2508.08686, 2025.



      
[5]

Nokia,
“Realistic power amplifier model for the new radio evaluation,”
3GPP TSG-RAN WG4 Meeting 79, Doc. R4-163314, 2016.



      
[6]

A. Yang, B. Yang, B. Zhang et al.,
“Qwen2.5 technical report,”
arXiv preprint arXiv:2412.15115, 2025.



      
[7]

Y. Gong, Y.-A. Chung, and J. Glass,
“AST: Audio Spectrogram Transformer,”
arXiv preprint arXiv:2104.01778, 2021.



      
[8]

A. Arnab, M. Dehghani, G. Heigold et al.,
“ViViT: A Video Vision Transformer,”
in Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV), 2021.



      
[9]

E. J. Hu, Y. Shen, P. Wallis et al.,
“LoRA: Low-Rank Adaptation of Large Language Models,”
in Proc. Int. Conf. Learn. Representations (ICLR), 2022.



      
[10]

J. Liu, S. Chen, X. He et al.,
“VALOR: Vision-Audio-Language Omni-Perception Pretraining Model and Dataset,”
IEEE Trans. Pattern Anal. Mach. Intell., vol. 47, no. 2, pp. 708–724, 2025.



      
[11]

G. Li, Y. Wei, Y. Tian, C. Xu, J.-R. Wen, and D. Hu,
“Learning to Answer Questions in Dynamic Audio-Visual Scenarios,”
in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR), 2022, pp. 19108–19118.



    




  - rev_ev_3483ae5b59c11274e02f600f · wrk_91de6c6b1edbaeeb8ec4cf5b · parsed_b252538f89125792a6aa9f83 [0, 8000): 
Energy-Gated Attention and Wavelet Positional

Encoding: Complementary Inductive Biases

for Transformer Attention



Athanasios Zeris iD 0009-0002-6907-2400
††thanks: Independent Researcher, Athens, Greece.
Correspondence: athzeris@gmail.com.

ORCID: 0009-0002-6907-2400.
Part of a five-paper series on spectral methods
in transformer attention.


Abstract

    
Standard transformer attention computes pairwise token
similarity but treats all tokens as equally salient
and all positions as equally local, regardless of the
informational structure of the input.
We identify two complementary inductive biases that
standard attention lacks: energy salience
(which tokens concentrate informational energy,
learned end-to-end without explicit frequency
decomposition) and scale-selective locality
(how far positional influence extends at each
frequency, implemented via Morlet wavelet encoding).
We address both with two simple components.
Energy-Gated Attention (EGA) gates value
aggregation by a learned energy estimate of key token
embeddings, computed via a single linear projection;
it selects what to attend to.
Morlet Positional Encoding (MoPE) replaces
fixed sinusoidal encodings with learned
Gaussian-windowed wavelets that adapt the joint
position-frequency localization to the corpus;
it specifies where attention operates at
each scale.
On TinyShakespeare, EGA alone achieves  +0.092 
validation loss improvement over standard attention
( +0.103  over Phase 1–3 baseline);
MoPE alone is  -0.032  (below baseline as a
standalone encoding); but their combination achieves
 +0.119  — more than the sum of parts.
This superadditivity, observed consistently across
two independent training runs, is the central empirical
finding: salience and locality are complementary
inductive biases, each addressing a gap the other cannot
fill alone.
Ablations confirm that structured spectral priors
(Morlet wavelet gates, scale-initialized heads,
fixed sinusoidal PE) consistently underperform their
unconstrained learned counterparts, while
complementary learned components interact
superadditively.
All experiments are at small scale ( \leq 6 M
parameters, character-level benchmarks, single seed);
larger-scale multi-seed validation is the most
important direction for future work.

  



1 Introduction



The transformer (Vaswani et al., 2017) computes
attention weights from query-key similarity alone.
This is powerful but structurally incomplete in two ways:
it does not model which tokens are intrinsically
informative (spectral salience), and it does not adapt
how far positional influence extends at each scale
(locality).
We propose two components that address each gap,
and show empirically that they are complementary.




Attention lacks salience.



Dot-product attention weights tokens by content
similarity to the current query, but not by their
intrinsic informational density.
A token at a morphological boundary, syntactic head,
or discourse marker carries disproportionate information
regardless of what the query is asking.
Standard attention has no mechanism to detect or exploit
this property.
EGA (Zeris, 2026) addresses this by
gating value aggregation with a learned energy estimate
— a scalar that is high for informationally
dense tokens and low for background tokens such as
function words, repeated patterns, and filler.
The gate is a single learned linear projection
costing  <0.3\%  parameter overhead.






Positional encoding lacks adaptive locality.



Standard sinusoidal PE (Vaswani et al., 2017)
assigns each embedding dimension a fixed frequency
with no spatial envelope: every position contributes
equally at every scale, regardless of context length
or the natural scale of the linguistic phenomenon
being encoded.
RoPE (Su et al., 2021) encodes relative rather
than absolute position, but still uses fixed frequencies
without Gaussian locality.
MoPE addresses this by replacing the fixed sinusoidal
basis with learned Gaussian-windowed wavelets.
Each embedding dimension learns its own center frequency
 \omega_{i}  and locality bandwidth  \sigma_{i} , providing
adaptive time-frequency localization.






The complementarity hypothesis.



EGA controls what to attend to (salience);
MoPE controls where attention is sensitive
at each scale (locality).
We hypothesize that these are orthogonal properties
of attention — neither can substitute for the other
— and that their combination provides a more complete
attention mechanism than either alone.






Main result.



The combination EGA-MORLET achieves val = 1.3550
on TinyShakespeare,  +0.119  over standard attention.
This exceeds the sum of components ( +0.092-0.032=+0.060 ) by  +0.059 , consistent with
complementarity rather than simple additivity.
The result is observed in two independent training
runs with different seeds, providing preliminary
evidence for robustness.






Supporting findings.



Five further experiments test predictions of the
spectral filtering interpretation of attention:
convolution attention (nonzero lags improve over
zero-lag dot product,  +0.007 );
scale-initialized heads (no benefit,  -0.007 ,
a negative result showing gradient descent discovers
scale structure without guidance);
spectral flux gating ( +0.012 , suggesting boundary
detection as a useful attention signal);
phase coherence gating ( -0.007 , suggesting phase
is not informative at character scale);
and a spectral cascade analysis showing qualitative
coarsening of spectral content across layers. Code available at:
https://github.com/AthanasiosZeris/energy-gated-attention.






Contributions.




1. 

A cross-correlation interpretation of
dot-product attention:  q_{i}\cdot k_{j}=C_{ij}(0) , establishing that standard
attention is the zero-lag value of a richer
spectral relationship.




2. 

MoPE: a localized wavelet positional
encoding that strictly generalizes sin/cos PE
( \sigma_{i}\to\infty  recovers sin/cos) and
provides a theoretical connection to RoPE
(phase structure in the  \sigma\to\infty  limit)
and ALiBi (zero-frequency locality limit).




3. 

Empirical demonstration that EGA and MoPE
are complementary inductive biases whose
combination is superadditive in a controlled
experiment.




4. 

A structured ablation showing which spectral
priors help vs fail, with interpretable
explanations for each outcome.












2 Method



2.1 Interpreting Attention as Cross-Correlation



Standard scaled dot-product attention computes:




	
 e_{ij}=\frac{q_{i}\cdot k_{j}}{\sqrt{d_{k}}}=C_{ij}(0) 	
	
(1)	


where  C_{ij}(\tau)=\sum_{d}q_{i}[d]\cdot k_{j}[d+\tau] 
is the cross-correlation at lag  \tau .
Standard attention is the zero-lag value of
this cross-correlation, discarding the full lag profile
 \{C_{ij}(\tau):\tau\neq 0\} .




We adopt the operational spectral interpretation
of Verma & Pilanci (2024): each coordinate of the
embedding dimension across token positions defines
a 1-D causal signal of length  T .
All spectral quantities are finite-window operational
estimates applied to nonstationary learned embeddings;
they should be read as approximations rather than
exact spectral theorems.




What zero-lag discards.



Three quantities are lost by collapsing to zero lag:




Scale selectivity.
The full cross-spectral density  S_{ij}(\omega)=Q_{i}^{*}(\omega)K_{j}(\omega)  shows which frequencies
contribute to the similarity.
The dot product integrates over all frequencies equally.




Lag structure.
 C_{ij}(\tau)  for  \tau\neq 0  measures how query
and key signals relate with temporal offsets.
Positive lags ( \tau>0 ): key leads query —
anticipatory structure.
Negative lags ( \tau<0 ): query leads key —
retrospective reference, anaphora.




Spectral salience.
The marginal energy  \int|K_{j}(\omega)|^{2}d\omega 
measures the total spectral content of position  j 
independently of the query.
EGA estimates this quantity directly.








2.2 Energy-Gated Attention (EGA)



EGA (Zeris, 2026) augments standard
attention with a learned en
  - rev_ev_458d1ae6d07b9fd66b20c3b2 · wrk_91de6c6b1edbaeeb8ec4cf5b · parsed_b252538f89125792a6aa9f83 [8000, 16000): ergy gate:




	
 \displaystyle e_{j} 	
 \displaystyle=w_{\mathrm{proj}}^{\top}x_{j}\quad\text{(energy projection)} 	
	
(2)	


	
 \displaystyle\tilde{e}_{j} 	
 \displaystyle=(e_{j}-\mu_{e})/(\sigma_{e}+\epsilon)\quad\text{(z-normalize)} 	
	
(3)	


	
 \displaystyle g_{j} 	
 \displaystyle=\sigma\!\left(\alpha(\tilde{e}_{j}-\tau)\right)\quad\text{(gate)} 	
	
(4)	


	
 \displaystyle\hat{A}_{ij} 	
 \displaystyle=\frac{A_{ij}\cdot g_{j}}{\sum_{k}A_{ik}\cdot g_{k}+\epsilon}\quad\text{(renormalize)} 	
	
(5)	


The gate  g_{j}\in(0,1)  is high for tokens whose
embeddings project strongly onto the learned direction
 w_{\mathrm{proj}}  — tokens carrying high energy
at the dominant projection direction.
The threshold  \tau  converges to  \approx 0.35 
regardless of initialization, corresponding to the
fraction of tokens carrying above-average energy
( \approx 36\% ) — consistent with the content word
fraction in English running text (Zeris, 2026).




EGA adds  d+2  parameters per head ( <0.3\% 
overhead) and no measurable computational cost.
It is causally implemented: the projection  w_{\mathrm{proj}}^{\top}x_{j} 
operates on position  j  only, satisfying the
causality requirement of Verma & Pilanci (2024).




On the term “energy salience.”



We use the term energy salience for the EGA
gate with the following precise meaning: by Parseval’s
identity, a linear projection over embedding dimensions
estimates a spectrally-weighted energy of the embedding
vector, so  w_{\mathrm{proj}}^{\top}x_{j}  is theoretically
motivated as an energy estimate.
We acknowledge that what  w_{\mathrm{proj}}  actually learns
end-to-end may be better described as a general
informational salience signal — it could learn to
detect syntactic headedness, token rarity, boundary
position, or frequency-selective energy, all of which
would produce the observed improvement.
Whether the gate specifically learns spectral energy
as opposed to other salience properties is testable
(by correlating gate outputs with DFT-computed spectral
energy of the embeddings) and we identify this as an
important direction for future work.
EGA is most precisely a learned energy gate;
the spectral framing provides theoretical motivation,
not a claim about the specific computational mechanism.








2.3 Morlet Positional Encoding (MoPE)



MoPE replaces fixed sinusoidal PE with learned
Gaussian-windowed wavelet encodings:




	
 \displaystyle\textsc{MoPE}{}(b,2i) 	
 \displaystyle=\cos(\omega_{i}b)\cdot e^{-b^{2}/2\sigma_{i}^{2}} 	
	
(6)	


	
 \displaystyle\textsc{MoPE}{}(b,2i+1) 	
 \displaystyle=\sin(\omega_{i}b)\cdot e^{-b^{2}/2\sigma_{i}^{2}} 	
	
(7)	


where  \omega_{i}  and  \sigma_{i}  are learned per
embedding dimension, initialized at dyadic spacing
with  \omega_{i}\sigma_{i}=5  (admissibility minimum).




Theoretical properties.



MoPE provides localized joint position-frequency
representations analogous to Gaussian-windowed wavelets.
Standard sin/cos PE is the degenerate case
 \sigma_{i}\to\infty :




	
 \lim_{\sigma_{i}\to\infty}\textsc{MoPE}{}(b,2i)=\cos(\omega_{i}b) 	
	
(8)	


MoPE therefore strictly generalizes sin/cos PE.






Connection to prior PE methods.



At the level of phase structure, RoPE recovers
sinusoidal phase behavior in the  \sigma_{i}\to\infty 
limit of MoPE applied to relative position; the
full RoPE mechanism additionally uses rotational
composition in complex query-key space, which is not
equivalent to setting  \sigma_{i}\to\infty  in the
additive MoPE encoding.
ALiBi corresponds to MoPE at zero frequency
(locality only, no oscillation).
MoPE is the unique generalization that provides
both adaptive frequency and adaptive locality.






Cross-correlation structure.



Substituting MoPE into the cross-correlation
 C_{i}(\tau)=\sum_{b}\textsc{MoPE}{}(b,2i)\cdot\textsc{MoPE}{}(b+\tau,2i) , assuming same-scale correlation
and neglecting boundary effects, gives up to
normalization constants:




	
 C_{i}(\tau)\propto e^{-\tau^{2}/4\sigma_{i}^{2}}\cdot\cos(\omega_{i}\tau) 	
	
(9)	


This has the form of a Morlet kernel in lag space.
Three properties are notable.




Persistence.
The Gaussian  e^{-\tau^{2}/4\sigma_{i}^{2}}  measures how
strongly scale- i  linguistic patterns persist over
 \tau  token steps.
Fine-scale dimensions (small  \sigma_{i} ) have rapidly
decaying cross-correlations, capturing character-level
local structure.
Coarse-scale dimensions (large  \sigma_{i} ) have slowly
decaying cross-correlations, capturing clause or
sentence-level dependencies.




Periodicity.
The cosine  \cos(\omega_{i}\tau)  encodes relative
position at frequency  \omega_{i}  — the same quantity
as RoPE’s rotation angle at the same frequency.




Heisenberg tradeoff.
Within the class of Gaussian-windowed representations,
the product  \Delta\tau\cdot\Delta\omega=1/2 
achieves the minimum uncertainty product permitted
by the Heisenberg bound.
MoPE provides the optimal tradeoff within this
class; sin/cos PE achieves  \Delta\omega=0 
(zero bandwidth) at the cost of  \Delta\tau=\infty 
(no locality).








2.4 Combined Model: Salience and Locality



The combined model EGA-MORLET applies EGA gating
to the attention weights computed under MoPE
positional encoding.
No architectural changes beyond these two components
are required.




The complementarity hypothesis predicts superadditivity:
EGA and MoPE address distinct and non-overlapping
properties of attention.
EGA improves attention by identifying which
tokens are informative (salience-aware).
MoPE improves attention by specifying where
positional influence extends at each scale (locality-aware).
Neither component encodes the information the other
provides.
Their combination should therefore achieve more than
either alone — a prediction we test empirically in
Section 4.








3 Theoretical Analysis



3.1 Why the Combination is Superadditive



The formal reason for superadditivity follows from
the complementarity of what EGA and MoPE provide.




EGA modifies the value aggregation step
by reweighting which tokens contribute.
MoPE modifies the score computation by
changing what position information is available.
These two operations modify different computational
steps and carry non-overlapping information, so their
combination can improve both simultaneously.




More precisely, the EGA-MORLET attention score is:




	
 e_{ij}^{\text{EGA-MORLET}}=\frac{q_{i}^{\text{MoPE}}\cdot k_{j}^{\text{MoPE}}}{\sqrt{d_{k}}}\cdot g_{j}^{\text{EGA}} 	
	
(10)	


where  q_{i}^{\text{MoPE}},k_{j}^{\text{MoPE}}  are
query/key vectors incorporating MoPE positional
information, and  g_{j}^{\text{EGA}}  is the spectral
energy gate.
The gate and the positional structure multiply —
they interact rather than add.






3.2 Why Structured Priors Fail



A consistent pattern across all four phases of this
experimental series is that unconstrained learned
projections outperform structured spectral priors:







Structured (fails)	
Learned (succeeds)	




Morlet energy gate	
Linear projection gate	


Daubechies DWT gate	
Linear projection gate	


Scale-init heads	
Random-init heads	


Sin/cos PE	
Learned PE embedding	






The exception is MoPE, which improves over sin/cos
— but only in combination with EGA.
The pattern suggests that the structure gradient
descent discovers in language models is non-sinusoidal,
non-orthogonal, and corpus-specific.
Structured priors designed for physical signal
analysis provide a useful inductive bias only when
they are genuinely complementary to what gradient
descent finds, not when they replicate or constrain it.






3.3 Spectral Cascade: Qualitative Layer Analysis



We define the spectral cascade profile:




	
 \text{Cascade}(l,a)=\mathbb{E}_{b,d}\!\left[\left|W_{\psi}[e^{(l)}_{d}](a,b)\right|\right] 	
	
(11)	


as the mean Morlet wavelet coefficient magnitude at
layer  l  and scale  a .
Under the operational spectral interpretation, this
estimates mean spectral energy at each scale and depth.




The cascade (Figure 1) show
  - rev_ev_03e52790dbd8b37f841f0d26 · wrk_3463a88d582e29caecbc263e · parsed_939c1671f3b4b9856e432e17 [0, 8000): 
Energy-Gated Attention: Spectral Salience

as an Inductive Bias for Transformer Attention



Athanasios Zeris iD 0009-0002-6907-2400
††thanks: Independent Researcher, Athens, Greece.
Correspondence: athzeris@gmail.com.

ORCID: 0009-0002-6907-2400.


Abstract

    
Standard transformer attention computes pairwise similarity
between queries and keys, treating all tokens as equally
salient regardless of their intrinsic informational content.
In turbulent fluid dynamics, coherent structures —
the energetically dominant, spatially organized patterns
that persist amid background chaos — carry a
disproportionate fraction of total energy and govern
all transport.
We propose that tokens play an analogous role in
transformer attention: informationally dense positions
(morphological boundaries, syntactic heads, discourse
markers) concentrate spectral energy and should attract
proportionally more attention than background tokens
(function words, repeated patterns, low-information filler).
We propose Energy-Gated Attention (EGA):
a simple modification that gates value aggregation by the
spectral energy of key token embeddings, computed by a
single learned linear projection that discovers the
dominant spectral mode of the embedding field.
On TinyShakespeare, EGA achieves  +0.103  validation
loss improvement with only  12{,}480  additional
parameters ( <0.26\%  overhead) and no measurable
computational cost.
The result is consistent on Penn Treebank ( +0.101 ),
demonstrating dataset independence.
A systematic ablation across three wavelet families
(fixed Morlet, Daubechies db2/db4, and a
parametric Morlet) establishes that fixed
structured bases are suboptimal — the optimal energy
direction is data-adaptive and non-sinusoidal —
while identifying learned wavelet packets as a
promising open direction.
The learned energy threshold converges to
 \tau\approx 0.35  independently of initialization,
corresponding to the fraction ( \approx 36\% ) of tokens
carrying above-average spectral energy in English text,
a stable linguistic property consistent with the
fraction of content words in running English text.

  



1 Introduction



The transformer (Vaswani et al., 2017) has become
the dominant architecture for language modelling.
Its core operation — scaled dot-product attention —
computes attention weights from query-key similarity,
then aggregates value vectors accordingly.
This mechanism is powerful but structurally incomplete:
it measures how relevant a token is to the
current query, but not how informative that token
is independently of the query.
Put simply: similarity selects what matches
the query; salience selects what matters.




Physical motivation: coherent structures
in turbulence.



In turbulent fluid dynamics, coherent structures
— organized, energetically dominant patterns that
persist amid the surrounding chaotic background —
carry a disproportionate fraction of total kinetic
energy and are responsible for most momentum and scalar
transport (Holmes et al., 1996).
The mathematical tools for identifying them —
Proper Orthogonal Decomposition, spectral energy
ordering, Reynolds number analysis — all begin from
the same principle: not all positions in a flow field
are equally important; energy selects what matters.




We propose that the same principle applies to the
embedding signals of transformer language models.
Verma & Pilanci (2024) establish that each coordinate
of the embedding dimension across the context window
defines a 1-D signal of length  L , and that signal
processing can be applied causally to these signals
inside decoder-only LLMs.
The spectral energy of such a signal at token position
 b  — the total power across all frequencies at that
position — is high at informationally dense locations
(morphological boundaries, syntactic heads, discourse
markers) and low at background positions (function words,
repeated patterns).
Standard attention is blind to this distinction.
EGA adds the missing component: a learned energy gate
that suppresses low-energy (background) tokens and
amplifies high-energy (coherent structure) tokens,
directly implementing the POD energy-ordering criterion
inside the attention mechanism.






Signal-theoretic grounding.



The appropriate theoretical framework is the
power spectral density of the embedding signal,
connected to its autocorrelation by the Wiener–Khinchin
theorem.
A linear projection of the embedding estimates a
spectrally weighted energy: the inner product between
the embedding and the learned direction weights the
contribution of each frequency component by the
direction’s spectral response.
The gate therefore learns the first principal component
of the embedding’s spectral energy distribution —
the direction of maximum spectral variance across the
corpus — and uses it to identify tokens that
concentrate energy in this dominant mode.






Neuroscience complement.



The turbulence and neuroscience motivations are
complementary rather than competing.
In neuroscience, selective attention integrates two
distinct processes (Corbetta & Shulman, 2002):
top-down (goal-directed) attention selects
stimuli relevant to the current task — the direct
analog of query-key similarity — and
bottom-up (stimulus-driven) attention captures
intrinsically salient stimuli automatically.
Standard transformers implement only the top-down
component.
EGA adds bottom-up spectral salience.
Turbulence provides the mathematical framework
(spectral energy, coherent structures, POD criterion);
neuroscience provides the functional interpretation
(what the gate does to the model’s attention behavior).
Code available at:
https://github.com/AthanasiosZeris/energy-gated-attention.






Contributions.




1. 

We propose EGA, grounding energy-based
attention gating in turbulence theory
(coherent structures, spectral energy ordering),
the Wiener–Khinchin theorem, and the
signal processing framework
of Verma & Pilanci (2024).




2. 

EGA achieves  +0.103  validation loss
improvement with  <0.26\%  parameter overhead,
consistent across two datasets and two
independent initializations.




3. 

We hypothesize that the improvement
grows with context length, providing
a theoretical argument for EGA addressing
long-context inefficiency; empirical
verification is left to future work.




4. 

Through ablation across fixed and parametric
wavelet families, we show that fixed structured
bases are suboptimal; we identify learned
wavelet packets as a promising open direction.




5. 

We identify  \tau\approx 0.35  as a stable
linguistic property corresponding to the fraction
of content words in English running text,
independently discovered from two different
initializations.












2 Related Work



Efficient and sparse attention.



Longformer (Beltagy et al., 2020) and
BigBird (Zaheer et al., 2020) reduce quadratic
complexity through fixed local and global windows.
EGA differs fundamentally: we do not impose
structural sparsity for computational efficiency, but
learn a content-adaptive gate grounded in spectral
energy.
The resulting gate produces data-dependent sparsity
whose threshold is physically motivated by the
coherent structure energy criterion.






Signal processing in neural networks.



Verma & Pilanci (2024) demonstrated that intermediate
embeddings in GPT-like architectures can be treated as
1-D signals across the token dimension, and that a
causal convolutional filter bank applied between
decoder layers accelerates convergence by up to 44%.
Their framework establishes the foundational signal
definition we adopt: each coordinate of the embedding
dimension across the context window is a 1-D causal
signal of length  L  on which signal processing can be
applied.
Our work applies spectral analysis inside the
attention mechanism, provides theoretical grounding via
the Wiener–Khinchin theorem and turbulence theory,
and achieves competitive improvement with dramatically
fewer parameters.




Tamkin et al. (2020) used Discrete Cosine
  - rev_ev_b75d3dc9c90b2fd88eb45eb5 · wrk_3463a88d582e29caecbc263e · parsed_939c1671f3b4b9856e432e17 [8000, 16000): 
Transforms to decompose BERT embeddings into five
spectral bands, showing that each band carries
distinct linguistic information (word-level, utterance,
document) and that a prism layer forcing neurons
to specialize at different scales improves multi-scale
representations.
They explicitly identified wavelets as the natural
extension of their spectral filter approach.
Lee-Thorp et al. (2022) replaced attention with Fourier
mixing in non-causal settings, showing that structured
token mixing with implicit positional encoding suffices
for most of BERT’s accuracy.
Neither applies spectral energy as a causal attention
gate in autoregressive pre-training.






Turbulence and coherent structures.



Proper Orthogonal Decomposition (Lumley, 1967; Sirovich, 1987) extracts energetically ordered
coherent structures from ensemble-averaged flow fields.
The POD energy criterion — retain modes whose energy
exceeds a threshold, suppress the background —
is mathematically identical to the EGA gate:
 g_{j}=\sigma(\alpha(\tilde{E}_{j}-\tau))  is a smooth
implementation of the POD truncation criterion.
Our subsequent papers in this series develop this
connection fully, applying POD to the transformer
attention field directly (Zeris, 2025).






Learned filter banks.



Sainath et al. (2015) showed that convolutional
filter banks learn task-optimal non-sinusoidal
time-frequency representations for speech, outperforming
fixed Fourier representations.
Our wavelet ablation independently reproduces this
finding in the LLM attention context: fixed sinusoidal
(Morlet) bases are suboptimal, and the fully learned
linear projection is best.






Wavelet decomposition in deep learning.



Wavelet-based feature extraction has been applied in
vision (Liu et al., 2019) and
audio (Zeghidour et al., 2021).
To our knowledge, no prior work applies wavelet-based
energy estimation as a causal attention gate in
language model pre-training, nor performs the fixed
vs. learned wavelet ablation we present here.








3 Method



3.1 Standard Attention



Given input  \mathbf{X}\in\mathbb{R}^{T\times d} :




	
 \mathbf{A}=\mathrm{softmax}\!\left(\frac{\mathbf{X}\mathbf{W}_{Q}(\mathbf{X}\mathbf{W}_{K})^{\top}}{\sqrt{d_{k}}}+\mathbf{M}\right),\quad\mathbf{Y}=\mathbf{A}\,\mathbf{X}\mathbf{W}_{V} 	
	
(1)	


Every attention weight  A_{ij}  is determined solely
by the similarity  q_{i}\cdot k_{j} , with no dependence
on the intrinsic spectral content of position  j .






3.2 Spectral Energy Gate



Theoretical basis.



Verma & Pilanci (2024) define the fundamental signal
object for LLM signal processing: for an architecture
with  N+1  decoder blocks, embedding dimension  E ,
and context length  L , each coordinate
 s^{(l)}_{d}(b)=e^{(l)}_{b,d}  for  b=0,\ldots,L-1 
is a 1-D causal signal of length  L .
This yields  NE  signals on which signal processing
may be applied, subject to the causality constraint:
operations at position  b  may use only past and
present values  b^{\prime}\leq b .




For each such signal, the Wiener–Khinchin theorem
connects its autocorrelation to its power spectral
density:




	
 S_{e}(\omega)=\mathcal{F}\{R_{ee}(\tau)\}=\mathcal{F}\{\mathbb{E}[e(b)\,e(b+\tau)]\} 	
	
(2)	


The total spectral energy  \int S_{e}(\omega)\,d\omega 
equals the signal variance by Parseval’s identity.
A linear projection  \mathbf{w}^{\top}\mathbf{x}_{b} 
estimates a spectrally weighted energy:




	
 \mathbf{w}^{\top}\mathbf{x}_{b}=\sum_{\omega}\hat{W}(\omega)\,\hat{X}_{b}(\omega) 	
	
(3)	


where  \hat{W}  and  \hat{X}_{b}  are the Fourier
transforms of  \mathbf{w}  and  \mathbf{x}_{b} .
The projection therefore acts as a spectrally selective
energy estimator, weighting each frequency component
by the learned direction’s spectral response.




Tokens whose embeddings project strongly onto this
direction carry concentrated spectral energy at the
dominant mode — they are the coherent
structures of the embedding field.
Background tokens project weakly — they are the
turbulent, low-energy fluctuations.
The gate suppresses the latter and amplifies the former,
implementing the POD energy-ordering criterion inside
the attention mechanism.






Gate formulation.



EGA augments standard attention with a four-step
energy gate applied to the key positions:




(1) Energy projection:
 e_{j}=\mathbf{w}_{\mathrm{proj}}^{\top}\mathbf{x}_{j}+b 




(2) Z-normalization:
 \tilde{e}_{j}=(e_{j}-\mu_{e})/(\sigma_{e}+\epsilon) 




(3) Sigmoid gate:
 g_{j}=\sigma\!\left(\alpha\,(\tilde{e}_{j}-\tau)\right) 




(4) Gate and renormalize:




	
 \hat{A}_{ij}=\frac{A_{ij}\cdot g_{j}}{\sum_{k}A_{ik}\cdot g_{k}+\epsilon},\quad\mathbf{Y}=\hat{\mathbf{A}}\,\mathbf{V} 	
	
(4)	





The renormalization in step (4) preserves the
sum-to-one property of attention weights and
ensures the gate does not scale down the output
magnitude.






Parameter overhead.



EGA adds  d+2  parameters per head:  d  for
 \mathbf{w}_{\mathrm{proj}} , one each for  \tau  and
 \alpha .
For our configuration ( d_{k}=32 ,  H=8 ,  L=6 ):
total overhead is  12{,}480  parameters, or  0.26\% 
of the  4{,}816{,}640 -parameter baseline.






Drop-in deployment.



EGA replaces only the value aggregation step.
Queries, keys, and values are computed identically
to standard attention.
The gate adds a single linear projection over the
input  \mathbf{x}_{j}  (not the key  k_{j} ), followed
by two scalar operations.
No architectural changes are required to the rest
of the transformer.






Signal definition and causality.



Following Verma & Pilanci (2024), the energy gate
at position  j  uses only  s^{(l)}_{d}(b^{\prime})  for
 b^{\prime}\leq j  — it is strictly causal.
The linear projection
 e_{j}=\mathbf{w}_{\mathrm{proj}}^{\top}\mathbf{x}_{j} 
operates on the embedding at position  j  only,
satisfying this constraint trivially.
The Morlet convolution variants (EGA-C, EGA-M)
enforce causality by left-only padding:

pad = F.pad(sig.unsqueeze(1), (2*L, 0), mode="reflect")

ensuring no operation looks at future latent
representations, consistent with the autoregressive
generation paradigm.






Relationship to LayerNorm.



LayerNorm normalizes each token’s embedding to unit
variance, which by Parseval’s identity corresponds
to normalizing total spectral energy to one.
EGA operates after LayerNorm, detecting
relative spectral energy differences that
persist despite global normalization: the projection
learns directions along which energy concentration
differs across positions even after the overall
scale has been removed.








3.3 Wavelet Families as Energy Estimators



To test whether structured wavelet bases can match the
data-adaptive linear projection, we replace
 \mathbf{w}_{\mathrm{proj}}  with three alternative
energy estimators:




Fixed Morlet wavelet (EGA-M).



The Morlet wavelet  \psi(t)=e^{i\omega_{0}t}e^{-t^{2}/2\sigma^{2}}  is parametric (learnable  \omega_{0},\sigma ) but constrained by the admissibility condition
 \omega_{0}\sigma\geq 5  to remain sinusoidal.
We use four scales with causal left-only padding,
as in Verma & Pilanci (2024).






Fixed Daubechies DWT (EGA-DB2, EGA-DB4).



We apply fixed (hardcoded) Daubechies db2 and db4
filter coefficients as energy estimators.
These are orthogonal wavelets with compact support,
satisfying exact Parseval energy preservation.
The detail coefficients at each decomposition level
provide scale-resolved spectral energy estimates.






Important caveat: fixed vs. learned.



EGA-DB2 and EGA-DB4 use fixed filter
coefficients—they cannot adapt to the data.
This makes the comparison with the learned linear
projection partially unfair.
A fully learned wavelet variant—where the filter
coefficients are initialized from db4 but trained
end-to-end—and, more powerfully, a
wavelet packet decomposition with best-basis
selection (Coifman & Wickerhauser, 1992) would provide
a fairer comparison.
We defer this to future work (Section 5)
and report the fixed wavelet results as a lower bound
on wh
  - rev_ev_0dd09f835ade5189c574f3ef · wrk_3463a88d582e29caecbc263e · parsed_939c1671f3b4b9856e432e17 [16000, 24000): at structured wavelet energy estimation can achieve.










4 Experiments



4.1 Experimental Setup



Datasets.



TinyShakespeare (Karpathy, 2015):
 1.1 M characters,  90\%/10\%  train/val split.
Penn Treebank (PTB) (Marcus et al., 1993):
 5.1 M train /  0.4 M val characters.
Both use character-level tokenisation to isolate
architectural contributions from tokenizer effects.






Architecture and training.



GPT-style decoder with  L=6 ,  H=8 ,  d=256 ,
context length  256 , dropout  0.1 .
Training: batch size  64 ,  5000  steps, cosine LR
decay from  3\times 10^{-4}  with  300 -step warmup,
AdamW ( \beta=(0.9,0.95) , weight decay  0.1 ),
gradient clipping  1.0 .
All ablation models trained on identical
mini-batches—any performance difference is
architectural, not due to data order.








4.2 Main Ablation: N_SCALES



Table 1: 
Ablation on TinyShakespeare.
All models on identical batches.
 \Delta  = improvement over BASE (positive = better).
Gap = val  -  train loss.




Model	
Val	
 \Delta 	
Gap	
Extra params	
Gate basis	


BASE	
1.4742	
—	
0.331	
0	
none	




EGA-4	
1.4088	
+0.065	
0.311	
49,920	
4 linear proj.	


EGA-2	
1.3950	
+0.079	
0.302	
24,960	
2 linear proj.	


EGA-C	
1.3745	
+0.100	
0.401	
1,377,216	
Causal conv	


EGA-1	
1.3712	
+0.103	
0.289	
12,480	
1 linear proj.	


EGA-M-F	
1.4733	
+0.001	
0.356	
960	
Morlet (param.)	





EGA-1 is optimal.
Adding more linear projection scales degrades
performance: EGA-4 ( +0.065 )  <  EGA-2 ( +0.079 )
 <  EGA-1 ( +0.103 ).
The first principal component of spectral energy is
sufficient; subsequent components are redundant given
that EGA-1 already learns the dominant spectral mode.
EGA-C achieves  +0.100  via causal temporal structure,
but at  110\times  the parameter cost of EGA-1.
EGA-1 also achieves the smallest generalisation
gap ( 0.289  vs  0.331  for BASE), consistent with
the hypothesis that spectral energy gating directs the
model toward transferable content representations —
the coherent structures of the embedding field.



 Refer to caption 
Figure 1: 
Validation loss curves for all ablation variants
(left), final validation loss bar chart (center),
and generalisation gap across training (right).
EGA-1 (orange) consistently leads from step 500
onward and achieves the smallest generalisation gap
of all models, confirming that energy gating improves
both performance and generalisation efficiency.





4.3 Cross-Dataset Generalization



Table 2: 
Cross-dataset results.
The improvement is consistent to three decimal places
across datasets with different genres and vocabulary sizes.




Dataset	
BASE	
EGA-1	
 \Delta 	
Consistent?	




TinyShakespeare (65 vocab)	
1.4742	
1.3712	
+0.1030	
—	


Penn Treebank (50 vocab)	
1.0897	
0.9889	
+0.1009	
✓	





The  +0.101  improvement on PTB is effectively
identical to  +0.103  on TinyShakespeare.
The two corpora differ in genre, vocabulary, and
statistical properties, making this consistency strong
evidence that energy gating is a dataset-independent
inductive bias capturing genuine linguistic coherent
structure rather than corpus-specific artifacts.






4.4 Sequence-Length Scaling Hypothesis



Hypothesis and motivation.



We hypothesize that  \Delta\mathcal{L}(T)  grows
monotonically with context length  T .
In short contexts, most tokens lie within mutual
attention range regardless of energy; the gate provides
limited benefit.
As context length grows, the ratio of high-energy
(coherent structure, content-carrying) to low-energy
(turbulent background, filler) tokens decreases,
making spectral salience increasingly informative.
If the improvement grows with  T , this directly
addresses the long-context inefficiency problem:
standard attention in long contexts attends to many
low-information tokens, diluting the useful signal.
EGA learns to suppress these automatically,
consistent with the POD criterion of discarding
low-energy modes.
We leave empirical verification of this hypothesis
to future work and provide the experimental protocol
in Appendix B.








4.5 Wavelet Family Ablation



Table 3: 
Wavelet family comparison on TinyShakespeare.
Fixed bases (EGA-DB2/DB4) use hardcoded filter
coefficients and cannot adapt to data.
Parametric Morlet (EGA-M-F) has learnable
 \omega_{0},\sigma  but remains sinusoidally
constrained.
This comparison is partially unfair to
wavelets: a learned wavelet packet variant would
likely outperform all fixed bases
(see Section 5).




Model	
Val	
 \Delta  BASE	
Basis	
Learned?	




EGA-1	
1.3712	
+0.103	
Linear	
Yes	


EGA-DB2	
1.4692	
+0.005	
Daub. db2	
No (fixed)	


EGA-M-F	
1.4733	
+0.001	
Morlet	
Partial	


EGA-DB4	
1.4748	
 -0.001 	
Daub. db4	
No (fixed)	


BASE	
1.4742	
—	
None	
—	





Fixed structured bases are suboptimal.



All fixed wavelet bases (EGA-DB2, EGA-DB4, EGA-M-F)
perform near baseline, dramatically below EGA-1.
This establishes a clear hierarchy: the less constrained
the energy basis, the better the result.






Daubechies beats Morlet among structured bases.



Among fixed structured options, db2 ( +0.005 )  > 
db4 ( -0.001 )  >  Morlet ( +0.001 ).
Daubechies wavelets, being orthogonal and non-sinusoidal,
outperform the sinusoidally-constrained Morlet.
The shorter support of db2 (4 taps) outperforms db4
(8 taps) for causal energy estimation, suggesting that
linguistic energy signals are better characterized by
local compact-support filters than by longer ones.






The admissibility boundary finding.



In EGA-M-F, all four learned scales converge to
 \omega_{0}\sigma=5.0  exactly — the minimum
admissibility constraint.
The model consistently pushes toward the boundary,
indicating it would prefer even more localized filters
that violate the sinusoidal zero-mean condition.
This is strong evidence that the optimal energy basis
for LLM embeddings is not a wavelet in the classical
sense — the optimal coherent structure basis for
character-level language lies at the admissibility
boundary, as close to DC-responding as the constraint
permits.






Caveat on fairness.



We emphasize that comparing learned linear projections
to fixed wavelet bases is not an entirely fair
evaluation of wavelet energy estimation.
A fully learned wavelet — where filter coefficients
are initialized from db4 but allowed to adapt — or
a wavelet packet decomposition with trainable basis
selection would represent the true potential of
structured wavelet energy gates.
The current results establish a lower bound on what
fixed wavelet bases can achieve; the upper bound
remains an open research question.



 Refer to caption 
Figure 2: 
Wavelet family comparison.
Left: validation loss curves showing
EGA-1 (orange) consistently below all wavelet
variants.
Center: final validation loss confirming
the hierarchy: learned  >  Daubechies  >  Morlet.
Right: taxonomy table summarising basis
type and key mathematical properties.
Note that EGA-DB2/DB4 use fixed hardcoded
coefficients; a learned wavelet variant would likely
narrow the gap to EGA-1.







4.6 Analysis of Learned Parameters



The  \tau\approx 0.35  convergence.



The energy threshold  \tau  converges to approximately
 +0.35  regardless of initialization.
From EGA-C (initialized randomly):  \tau\in[0.354,0.344,0.341,0.323]  per scale.
From EGA-M-Fixed (initialized at  0.0 ):
 \tau\in[0.373,0.409,0.376,0.284] .
Under a standard normal distribution,  \tau=0.35 
corresponds to:




	
 P(\tilde{e}_{j}>0.35)=1-\Phi(0.35)\approx 0.363 	
	
(5)	


Approximately  36\%  of tokens are above threshold.
This fraction corresponds roughly to the fraction of
character positions that constitute content words in
English ( 30 – 40\%  of running text by character
count).
We conjecture this is a stable statistical property
of English linguistic information density — the
fraction of tokens that constitute the energetically
dominant coherent structures of the language signal.






Scale weights are near-uniform.



In EGA-C, learned scale combination weights converge
to  [0.226,0.25
  - rev_ev_581e8ddb58d99f00da2c417a · wrk_12415c584d84b8f47550531e · abs_2d6c59a7546c97368fd09bf4 [0, 1058): 3D point cloud perception remains tightly coupled to custom CUDA operators for spatial operations, limiting portability and efficiency on non-NVIDIA, AMD, and embedded hardware. We introduce PointTransformerX (PTX), a fully PyTorch-native vision transformer backbone for 3D point clouds, removing all custom CUDA operators and external libraries while retaining competitive accuracy. PTX introduces 3D-GS-RoPE, a rotary positional embedding that encodes 3D spatial relationships directly in self-attention without neighborhood construction, and further replaces sparse convolutional patch embedding with a linear projection. PTX explores inference-time scaling of attention windows to improve accuracy without retraining. With a redesigned feed-forward network, PTX achieves 98.7\% of PointTransformer V3's accuracy on ScanNet with 79.2\% fewer parameters and executing 1.6\times faster while requiring just 253 MB memory. PTX runs natively on NVIDIA GPUs, AMD GPUs (ROCm), and CPUs, providing an efficient and portable foundation for point cloud perception.

## 备注

1. 本报告由大语言模型生成，请注意。

---

## 十一、报告局限

- NP-1：比较证据不足，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：比较证据不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-3：比较证据不足，尚不能作出新颖性判断。
- NP-3：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_5c4754187d86b02f6751b268: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_9b4726fb664bc69ca5e7a543: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_0b93afa1bc5525b693bcfb58: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 2 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：An explicit execution budget denial prevents automatic continuation.
- NP-2 恢复停止：An explicit execution budget denial prevents automatic continuation.
- NP-3 恢复停止：An explicit execution budget denial prevents automatic continuation.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_5c4754187d86b02f6751b268：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_9b4726fb664bc69ca5e7a543：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_0b93afa1bc5525b693bcfb58：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Kwai Summary Attention Technical Report：[https://arxiv.org/pdf/2604.24432](https://arxiv.org/pdf/2604.24432)
- LiSA: Linear Stochastic Attention for Long-Range Visual Modeling：[https://arxiv.org/pdf/2611.04216](https://arxiv.org/pdf/2611.04216)
- FreqFormer: Hierarchical Frequency-Domain Attention with Adaptive Spectral Routing for Long-Sequence Video Diffusion Transformers：[https://arxiv.org/pdf/2604.22808](https://arxiv.org/pdf/2604.22808)
- LayoutMamba: Efficient Document Layout Analysis with Hybrid Mamba-Transformer Networks：[https://arxiv.org/pdf/2610.34879](https://arxiv.org/pdf/2610.34879)
- BioBigBird: A Sparse Attention Model for Long-Range Dependency Processing in Biomedical Text：[https://arxiv.org/pdf/2610.11430](https://arxiv.org/pdf/2610.11430)
- MS-GLA: Multi-Scale Gated Linear Attention for Addressing Representational Bottlenecks via Multi-Temporal Resolution：[https://arxiv.org/pdf/2609.35664](https://arxiv.org/pdf/2609.35664)
- ADPTNet: Adaptive with Prescriptive Timescales Non-Linear SSM for Sequence Modelling：[https://arxiv.org/pdf/2609.34034](https://arxiv.org/pdf/2609.34034)
- nnMNet: Baseline for Martian Terrain Semantic Segmentation：[https://arxiv.org/pdf/2608.29609](https://arxiv.org/pdf/2608.29609)
- Learning Transposition-Invariant Interval Features from Symbolic Music and Audio：[https://arxiv.org/pdf/1806.08236](https://arxiv.org/pdf/1806.08236)
- Self-Similarity-Based and Novelty-based loss for music structure analysis：[https://arxiv.org/pdf/2309.02243](https://arxiv.org/pdf/2309.02243)
- StructFormer: Document Structure-based Masked Attention and its Impact on Language Model Pre-Training：[https://arxiv.org/pdf/2411.16618](https://arxiv.org/pdf/2411.16618)
- SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：[https://arxiv.org/pdf/2211.08141](https://arxiv.org/pdf/2211.08141)
- Is Bottom-Up Attention Useful for Scene Recognition?：[https://arxiv.org/pdf/1307.5702](https://arxiv.org/pdf/1307.5702)
- PAPR-Aware Multimodal Token Transmission in MLLM-Based Multiuser Networks：[https://arxiv.org/pdf/2609.08464](https://arxiv.org/pdf/2609.08464)
- Energy-Gated Attention and Wavelet Positional Encoding: Complementary Inductive Biases for Transformer Attention：[https://arxiv.org/pdf/2605.26355](https://arxiv.org/pdf/2605.26355)
- Energy-Gated Attention: Spectral Salience as an Inductive Bias for Transformer Attention：[https://arxiv.org/pdf/2605.21842](https://arxiv.org/pdf/2605.21842)
- PointTransformerX: Portable and Efficient 3D Point Cloud Processing without Sparse Algorithms：[https://arxiv.org/pdf/2604.24169](https://arxiv.org/pdf/2604.24169)
- Improving Compositional Attribute Binding in Text-to-Image Generative Models via Enhanced Text Embeddings：[https://arxiv.org/pdf/2406.07844](https://arxiv.org/pdf/2406.07844)
- The Impact of Positional Encodings on Multilingual Compression：[https://arxiv.org/pdf/2109.05388](https://arxiv.org/pdf/2109.05388)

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

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
