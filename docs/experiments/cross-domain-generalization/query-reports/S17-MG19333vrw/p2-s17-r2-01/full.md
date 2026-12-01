# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | XXxx年xx月xx日 |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T09:21:09+00:00 |
| 材料所属时间 | 2026-11-30T08:33:39+00:00 至 2026-11-30T09:21:09+00:00 |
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

- 提出面向音乐长序列生成的细-粗粒度注意力机制FC-Attention：对结构相关小节进行细粒度token级注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息建模与注意力计算、存储开销控制。
- 提出基于音乐相似度统计分析重复结构并确定结构相关小节的方法，将统计得到的结构相关小节用于FC-Attention的细粒度关注范围。
- 针对音乐token序列的时序表达，采用小节和节拍信息构建位置表示，并与token embedding拼接后经线性层映射，作为每个token的最终表示。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s17-r2-01 |
| 输入来源 | mineru |
| 页数 | 74 |
| 参考文献数量 | 85 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出面向音乐长序列生成的细-粗粒度注意力机制FC-Attention：对结构相关小节进行细粒度token级注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息建模与注意力计算、存储开销控制。 | Proposes FC-Attention, a fine- and coarse-grained attention mechanism for long-sequence music generation: it applies token-level attention to structure-related bars and attends only to summary tokens of other bars, balancing music-structure modeling with reduced attention computation and storage. |
| NP-2 | 提出基于音乐相似度统计分析重复结构并确定结构相关小节的方法，将统计得到的结构相关小节用于FC-Attention的细粒度关注范围。 | Proposes analyzing repetition structures through music similarity statistics and using the results to determine the structure-related bars that define the fine-grained attention scope of FC-Attention. |
| NP-3 | 针对音乐token序列的时序表达，采用小节和节拍信息构建位置表示，并与token embedding拼接后经线性层映射，作为每个token的最终表示。 | For temporal representation of music token sequences, constructs positional representations from bar and beat information, concatenates them with token embeddings, and maps them through a linear layer to obtain each token's final representation. |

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
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"long-sequence attention" OR all:"efficient attention")`（arxiv；零命中）
  - `(all:"hierarchical attention" OR all:"multi-scale attention") AND (all:"summary tokens" OR all:"landmark tokens")`（arxiv；零命中）
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"long-range dependency" OR all:"musical structure")`（arxiv；有命中）
  - `(all:"music generation" OR all:"symbolic music generation") AND (all:"long-range dependency" OR all:"musical structure") AND (all:"linear attention" OR all:"sparse attention")`（arxiv；零命中）
- **NP-2**
  - `(all:"music self-similarity" OR all:"musical repetition") AND (all:"bar-level attention" OR all:"structure-aware attention")`（arxiv；零命中）
  - `(all:"self-similarity matrix" OR all:"recurrence plot") AND (all:"music structure analysis" OR all:"musical form analysis")`（arxiv；有命中）
  - `(all:"structure-aware attention" OR all:"hierarchical attention") AND (all:"music generation" OR all:"symbolic music generation")`（arxiv；执行失败）
  - `(all:"music repetition structure" OR all:"musical repetition") AND (all:"similarity matrix" OR all:"self-similarity matrix")`（arxiv；零命中）
  - `(all:"self-similarity matrix" OR all:"recurrence plot") AND (all:"repeated sections" OR all:"musical repetition")`（arxiv；有命中）
  - `(all:"music attention" OR all:"musical attention") AND (all:"bar-level attention" OR all:"bar-wise attention")`（arxiv；零命中）
- **NP-3**
  - `(all:"music language model" OR all:"symbolic music modeling") AND (all:"bar position embedding" OR all:"beat position embedding")`（arxiv；零命中）
  - `(all:"hierarchical positional encoding" OR all:"multi-scale positional encoding") AND (all:"token embedding" OR all:"item embedding")`（arxiv；零命中）
  - `(all:"music sequence model" OR all:"symbolic music modeling") AND (all:"metrical position" OR all:"rhythmic position")`（arxiv；零命中）
  - `(all:"symbolic music modeling" OR all:"music language model") AND (all:"bar position" OR all:"beat position")`（arxiv；零命中）
  - `(all:"hierarchical positional encoding" OR all:"relative positional encoding") AND (all:"token embedding" OR all:"item embedding")`（arxiv；有命中）
  - `(all:"symbolic music" OR all:"music sequence") AND (all:"metrical structure" OR all:"rhythmic structure")`（arxiv；有命中）
  - `(all:"music sequence modeling" OR all:"symbolic music") AND (all:"positional encoding" OR all:"position embedding" OR all:"temporal representation")`（arxiv；有命中）
  - `(all:"music sequence modeling" OR all:"symbolic music") AND (all:"positional encoding" OR all:"position embedding" OR all:"temporal representation") AND (all:"bar position" OR all:"beat position" OR all:"metrical position")`（arxiv；执行失败）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-R2-SEMANTIC-1 | feature_supplement | 2 | 因 Reviewer 指出关键语义特征仍无法判断，补充核查相关文献的原文方法描述：相似度统计是否用于识别或分析音乐重复结构，是否据此确定结构相关小节，以及注意力是否直接将这些小节作为细粒度关注对象；同时核验是否有单篇文献披露这一完整组合。现有材料涉及自相似矩阵学习、音乐结构分析或边界检测，但未确认上述组合；本任务聚焦缺失特征及其组合证据，不重复既有的一般相似性建模与边界检测方向。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-R2-COUNT-1 | research_gap | 2 | 因该查新点最终有效证据为0、尚缺至少1项而开展补充调研。面向音乐信息检索、符号音乐建模及相关序列模型，调查音乐时序位置表示与token表示融合的既有技术；需要获得可核验的文献证据，说明其是否使用小节和节拍信息替代token绝对序列位置，以及是否分别形成小节、节拍表示，与token embedding拼接后经线性映射得到最终表示。此前英文初检在arXiv围绕bar/beat position embedding、层级或多尺度位置编码及metrical/rhythmic position等相近表述执行查询但无候选；本任务应扩大研究领域与概念表述覆盖，而非重复原有窄范围查询。 |
| NP-3 | T-R2-QUERY-1 | replan_query | 2 | 触发原因：此前英文查询均成功执行但返回零候选。请调整研究范围，面向音乐序列模型中的时序表示与位置编码方法，重点寻找利用小节和节拍信息形成位置表示、并与token表示融合以构成最终表示的研究证据。与已执行任务的区别：不再局限于音乐语言模型/符号音乐建模与小节或节拍位置术语的组合，也不局限于层级/多尺度位置编码与嵌入的组合；应从更广的音乐序列时序表示和位置编码研究方向考察相关工作。需要能够判断其位置表示所依据的信息、与token表示的结合方式及最终表示形成机制的文献证据。 |

### 5.5 元数据核验来源

arxiv

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 2 轮检索计划，生成 20 张原始证据卡；Validator 通过 16 张，报告采用 16 张，拒绝 4 张。

### 6.2 相关文献

### card_ba6caa222963fc15d0fe0098 · MusicLayout: Explicit Structural Planning for Controllable Text-to-Music Generation

- 查新点：NP-1
- 主要贡献：提出 MusicLayout 这一显式、时间对齐的音乐结构规划表示，并将其纳入统一自回归文本到音乐框架：模型先生成可检查和修改的布局，再据此生成音频 token，以支持长程结构组织与布局级控制。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - MusicLayout: Explicit Structural Planning for Controllable Text-to-Music Generation：https://arxiv.org/pdf/2608.09035
    - 引文：We develop a unified autoregressive framework for<br>layout planning and audio generation, where a single model<br>first produces an explicit MusicLayout plan and then continues to<br>generate audio tokens conditioned on the preceding layout within a single<br>sequence. By making musical planning explicit, this framework<br>supports long-range structural organization and layout-level control.
    - 位置：artifact parsed_945d5e4e3f7c492ad071051f chars:5767-6147
  - MusicLayout: Explicit Structural Planning for Controllable Text-to-Music Generation：https://arxiv.org/pdf/2608.09035
    - 引文：MusicLayout externalizes temporal musical organization as a structured,<br>human-readable sequence that bridges high-level structural intent and<br>audio-token generation. It follows three design principles: temporal<br>alignment, hierarchical organization, and controllability.
    - 位置：artifact parsed_945d5e4e3f7c492ad071051f chars:8595-8864

### card_2d5d8990303fca0c614612e6 · MIDI-REPA: Improving Text-to-Music Generation with Symbolic Representation Alignment

- 查新点：NP-1
- 主要贡献：提出 MIDI-REPA 表征对齐框架，利用自动音乐转录生成的 MIDI 监督，将符号表示与 flow-matching DiT 的中间表示对齐，以改进文本到音乐生成。
- 相关性：0.62
- 置信度：0.96
- 来源：
  - MIDI-REPA: Improving Text-to-Music Generation with Symbolic Representation Alignment：https://arxiv.org/pdf/2610.20967
    - 引文：State-of-the-art text-to-music models increasingly rely on scaling model capacity, data, and compute, while still learning musical structure directly from dense audio. Yet melody, rhythm, harmony, and structure can be represented compactly in symbolic form. We introduce MIDI-REPA, a representation-alignment framework that derives MIDI supervision from automatic music transcription (AMT) to align intermediate representations of a flow-matching DiT. Building on the 122M-parameter FluxAudio-S baseline from the 2026 ICME Academic Text-To-Music Challenge, we investigate what, where, and when to align. Aligning a MuScriptor-derived piano roll with an early DiT layer throughout the full flow trajectory performs the best. Without additional training data or techniques, MIDI-REPA remains
    - 位置：artifact abs_d6d43908465dfcaaabb9371c chars:0-789
  - MIDI-REPA: Improving Text-to-Music Generation with Symbolic Representation Alignment：https://arxiv.org/pdf/2610.20967
    - 引文：competitive on the ATTM objective metrics while remaining trainable on a single RTX 3090 in about 31 hours. Our results highlight symbolic supervision as a simple and inexpensive learning signal for improving text-to-music generation. We release our transcription pipeline, JamendoMIDI, training code, and audio samples at https://midi-repa.vaclis.net.
    - 位置：artifact abs_d6d43908465dfcaaabb9371c chars:790-1142

### card_81b7f01c96cd33b1ab06bfda · Harmonic Representations in Symbolic Music Transformers are Localized and Controllable

- 查新点：NP-1
- 主要贡献：研究符号音乐 Transformer 对和声结构的内部表征及其可控性：以 Bach 众赞歌上的 Aria 模型为例，发现和声决策的因果定位从中间层起逐渐增强，并展示可通过操控对应的潜在方向改变和声输出，同时保持结构连贯性与生成质量。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - Harmonic Representations in Symbolic Music Transformers are Localized and Controllable：https://arxiv.org/pdf/2610.15957
    - 引文：Transformer models trained on symbolic music have become remarkably capable. However, it is yet unclear how they represent music structure, and whether understanding their internal representations can be used to unlock methods for model control. We examine this through a case study of harmonic analysis: when a music transformer navigates a cadence, what does it internally "know" about its harmonic context, and can that knowledge be used to affect the generation? Using Aria, a LLaMA-based symbolic music transformer evaluated on Bach chorales, we find that harmonic decisions are causally localized progressively from middle layers onward. Linear probes show that mode becomes decodable in the same layer range where patching identifies growing causal effect, while key identity emerges later.
    - 位置：artifact abs_28b9e415b455f98fb9183565 chars:0-797
  - Harmonic Representations in Symbolic Music Transformers are Localized and Controllable：https://arxiv.org/pdf/2610.15957
    - 引文：We then confirm these representations are actionable for music generation control: steering via latent directions corresponding to harmonic changes reliably produces a deceptive or minor resolution, while preserving structural coherence and generation quality. This demonstrates that, at inference time, the model's internal harmonic knowledge can be directly manipulated to control the harmonic output.
    - 位置：artifact abs_28b9e415b455f98fb9183565 chars:798-1201

### card_0ce8d5589924f1a7d757d3fa · StepAudio 3 Music Technical Report

- 查新点：NP-1
- 主要贡献：提出 StepAudio 3 Music，一种支持显式音乐规划和开放域文本控制的长篇音乐生成模型；其技术方案包括音乐 Tokenizer、流匹配扩散 Transformer，以及先生成 ABC 中间编曲计划再预测音乐 token 的自回归模型。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - StepAudio 3 Music Technical Report：https://arxiv.org/pdf/2609.16034
    - 引文：We introduce StepAudio 3 Music, a large-scale, long-form music generation model that supports explicit musical planning and open-domain text-controlled generation. The StepAudio Music Tokenizer represents audio as a 50-Hz stream from a 65536-entry single codebook, using semantically informed self-supervised and multi-task training to preserve musical structure and reconstruction-relevant information. A flow-matching diffusion Transformer (DiT) predicts continuous StepAudio VAE latents, which our VAE decoder converts into 48-kHz audio. This discrete-continuous design is guided by comparisons of single-codebook VQ, Semantic and Acoustic RVQ, and different DiT configurations. For explicit planning, a Mixture-of-Experts autoregressive model uses ABC notation to produce an intermediate
    - 位置：artifact abs_ec8d34d2b8def04027325a54 chars:0-791
  - StepAudio 3 Music Technical Report：https://arxiv.org/pdf/2609.16034
    - 引文：arrangement plan (ABC-CoT) before predicting music tokens, making harmony, rhythm, and melodic structure part of the generation context. A progressive training curriculum and supervised fine-tuning support song and instrumental generation, accompaniment generation from dry vocals, and cover-song synthesis for up to 5 minutes and 30 seconds. With reinforcement learning via direct preference optimization (DPO), the final model achieves the highest AudioBox Content Enjoyment, Content Usefulness, and Production Quality scores and the highest MuQ-MuLan similarity among the evaluated systems, with competitive SongBench results. On the preliminary Artificial Analysis Music Arena Vocals leaderboard, it obtains a Quality Elo of 1105, behind only Suno V5.5 and Mureka and ahead of Suno V5, MiniMax
    - 位置：artifact abs_ec8d34d2b8def04027325a54 chars:792-1589

### card_1e9c70e947f2c82832db9311 · Rethinking Music Tokenization: A Semantic Codec toward High-Fidelity LLM Music Generation

- 查新点：NP-1
- 主要贡献：提出 MuSeC 音乐语义 codec，从混合信号中直接分解语义与声学内容，在保留高保真重建所需信息的同时生成更适合语言模型建模的离散单元。
- 相关性：0.48
- 置信度：0.98
- 来源：
  - Rethinking Music Tokenization: A Semantic Codec toward High-Fidelity LLM Music Generation：https://arxiv.org/pdf/2609.21240
    - 引文：Discrete audio tokenization has become the critical interface between raw waveforms and autoregressive modeling in recent music generation. As a result, music tokenizers must simultaneously support high-fidelity reconstruction and produce discrete sequences that remain amenable to language modeling. Existing reconstruction-oriented tokenizers often mix musical structure with fine acoustic details, producing high-entropy tokens that are hard to model. In contrast, semantics-guided alternatives are designed for speech and do not fit music well, often hurting reconstruction quality. We address these trade-offs by rethinking music tokenization around a measurable notion of music semantic content grounded in downstream Music Information Retrieval tasks. Guided by this definition, we propose
    - 位置：artifact abs_f28daf015bb7cea4d82ad135 chars:0-796
  - Rethinking Music Tokenization: A Semantic Codec toward High-Fidelity LLM Music Generation：https://arxiv.org/pdf/2609.21240
    - 引文：MuSeC, a music semantic codec that factorizes semantic and acoustic content directly from mixed signals without source separation. MuSeC preserves information required for high-fidelity reconstruction while producing more LM-friendly discrete units. Empirically, it improves reconstruction quality and yields more predictable token sequences, providing a practical foundation toward high-fidelity LLM music generation. Demos are available at https://longwaytog0.github.io/MuSeC/.
    - 位置：artifact abs_f28daf015bb7cea4d82ad135 chars:797-1276

### card_27e3f9a1d03b09b7145cbe67 · MusiChat: Vibe Composing for Music Creation

- 查新点：NP-1
- 主要贡献：MusiChat 是一个通过自然语言交互和迭代修改支持人机协作音乐创作的对话式系统；其核心是分层可控音乐生成框架，将歌词对齐的音乐结构生成与表现性表层实现分开，并支持保留结构的编辑和风格转换。
- 相关性：0.42
- 置信度：0.96
- 来源：
  - MusiChat: Vibe Composing for Music Creation：https://arxiv.org/pdf/2607.24873
    - 引文：Recent advances in AI music generation have enabled users to create complete musical pieces from natural-language prompts. However, most existing systems follow a prompt-and-regenerate paradigm, making iterative refinement difficult because users must repeatedly recreate compositions instead of directly evolving existing musical ideas. We present MusiChat, a conversational vibe composing system that enables collaborative human-AI music creation through natural-language interaction and iterative refinement. At the core of MusiChat is a hierarchical controllable music generation framework that separates lyric-aligned musical structure generation from expressive surface realization, allowing flexible stylistic transformations and structure-preserving edits. The system integrates a large
    - 位置：artifact abs_368c115079349f1f8ce41f84 chars:0-794
  - MusiChat: Vibe Composing for Music Creation：https://arxiv.org/pdf/2607.24873
    - 引文：language model with a hybrid symbolic music engine through a memory-augmented architecture that maintains the active composition state and user history across interactions. A hybrid intent-routing mechanism further enables efficient interpretation of both precise musical edits and open-ended creative requests. Rather than regenerating compositions from scratch, MusiChat incrementally transforms an evolving musical artifact while preserving relevant musical structure and user intent. We evaluate MusiChat through objective analysis and human studies, achieving 95.31% and 100% accuracy for single- and multi-turn interactions, respectively, and obtaining like-to-dislike ratios of 2:1 for melody naturalness and 3:1 for musical quality. Our results demonstrate that MusiChat supports coherent
    - 位置：artifact abs_368c115079349f1f8ce41f84 chars:795-1591
  - MusiChat: Vibe Composing for Music Creation：https://arxiv.org/pdf/2607.24873
    - 引文：multi-turn music authoring and interactive human-AI co-creation through a conversational interface.
    - 位置：artifact abs_368c115079349f1f8ce41f84 chars:1592-1691

### card_9d3945c3c6ff48148c0ea8e2 · FlowSonic: Stable Zero-Shot Music Editing via High-Order Trajectory Integration

- 查新点：NP-1
- 主要贡献：提出 FlowSonic，一种基于预训练 rectified-flow 扩散 Transformer 的零样本音乐编辑框架；通过确定性反演、复用反演期间提取的交叉注意力表示以保留音乐结构，并引入高阶 ODE 求解器提升反演与生成过程的数值稳定性。
- 相关性：0.48
- 置信度：0.97
- 来源：
  - FlowSonic: Stable Zero-Shot Music Editing via High-Order Trajectory Integration：https://arxiv.org/pdf/2607.17526
    - 引文：Zero-shot text-guided editing of real-world music recordings requires balancing semantic modification with faithful preservation of the original musical structure. Although recent diffusion transformers trained with rectified flow have achieved remarkable success in text-to-music generation, extending them to edit existing recordings remains challenging because editing requires accurate deterministic inversion, reliable structural preservation, and numerically stable integration throughout the inversion and generation processes. We present FlowSonic, a zero-shot music editing framework built upon a pretrained diffusion transformer trained with rectified flow. FlowSonic first deterministically inverts a real-world recording into the latent space and preserves its musical structure during
    - 位置：artifact abs_bec7d29ad63d7cf7cb0e4dfd chars:0-797
  - FlowSonic: Stable Zero-Shot Music Editing via High-Order Trajectory Integration：https://arxiv.org/pdf/2607.17526
    - 引文：editing by reusing cross-attention representations extracted during inversion. To improve the numerical reliability of inversion-based editing, we introduce a high-order ODE solver and systematically investigate how different numerical integration schemes influence trajectory stability, structural preservation, and semantic controllability. Comprehensive experiments on timbre-transfer and genre-modification tasks demonstrate that FlowSonic consistently outperforms existing music editing methods across semantic alignment, harmonic preservation, structural consistency, and perceptual audio quality. We further provide geometric and empirical analyses showing how the proposed numerical integration strategy improves latent trajectory stability and leads to more reliable music editing.
    - 位置：artifact abs_bec7d29ad63d7cf7cb0e4dfd chars:798-1588

### card_3aa3b7796e59704f1e9c87e7 · Self-Similarity-Based and Novelty-based loss for music structure analysis

- 查新点：NP-2
- 主要贡献：提出用于音乐结构边界检测的监督学习方法，联合优化基于学习特征构造的自相似矩阵损失与基于该矩阵估计新颖度分数的损失，并通过自注意力学习依赖曲目上下文的相对特征。
- 相关性：0.78
- 置信度：0.99
- 来源：
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：Music Structure Analysis (MSA) is the task aiming at identifying musical segments that compose a music track and possibly label them based on their similarity. In this paper we propose a supervised approach for the task of music boundary detection. In our approach we simultaneously learn features and convolution kernels. For this we jointly optimize -- a loss based on the Self-Similarity-Matrix (SSM) obtained with the learned features, denoted by SSM-loss, and -- a loss based on the novelty score obtained applying the learned kernels to the estimated SSM, denoted by novelty-loss. We also demonstrate that relative feature learning, through self-attention, is beneficial for the task of MSA. Finally, we compare the performances of our approach to previously proposed approaches on the
    - 位置：artifact abs_80e98e78ca28852732d9a1ee chars:0-791
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：We propose to learn the kernels  \mathbf{K}^{\theta}  such that when convolved with the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  (see eq.(2)) along its main diagonal the resulting estimated novelty score  \mathbf{\hat{n}}_{i}^{\theta}  approximate a ground-truth novelty score  \mathbf{n}_{i} .<br>This kernel convolution can be simply implemented as an extra convolution layer (without bias) on top of the estimated ssm  \mathbf{\hat{S}}_{ij}^{\theta}  with a sigmoid output activation.<br>We then define the novelty-loss as
    - 位置：artifact parsed_0c0ac493d6f3d689770f1cb7 chars:12845-13370
  - Self-Similarity-Based and Novelty-based loss for music structure analysis：https://arxiv.org/pdf/2309.02243
    - 引文：We advocate here that for the task of msa the projection of  \mathbf{X}_{i}  should depend on its context.<br>The motivation for doing so is that the features that highlight the temporal structure of a music track usually depend on the track itself.<br>For example, if the instrumentation or the timbre remains constant over the track, the structure may arise from variation of the harmonic content; in other cases, it will be the opposite.<br>Therefore, feature learning for msa should be made relative-to-a-track.
    - 位置：artifact parsed_0c0ac493d6f3d689770f1cb7 chars:13747-14253

### card_42f45ee87a21c9ba87301e88 · SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss

- 查新点：NP-2
- 主要贡献：提出 SSM-Net，通过训练深度编码器，使其生成的自相似矩阵逼近标注得到的真实自相似矩阵，从而学习用于音乐结构分析的音频特征，并在 RWC-Pop 数据集上评估该训练范式。
- 相关性：0.78
- 置信度：0.97
- 来源：
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：In this paper, we propose a new paradigm to learn audio features for Music Structure Analysis (MSA). We train a deep encoder to learn features such that the Self-Similarity-Matrix (SSM) resulting from those approximates a ground-truth SSM. This is done by minimizing a loss between both SSMs. Since this loss is differentiable w.r.t. its input features we can train the encoder in a straightforward way. We successfully demonstrate the use of this training paradigm using the Area Under the Curve ROC (AUC) on the RWC-Pop dataset.
    - 位置：artifact abs_0334f96d431e60a26bde8c7c chars:0-530
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：Generating a ground-truth SSM  \mathbf{S}_{ij} .<br>To generate  \mathbf{S}_{ij} , we rely on the homogeneity assumption, i.e. we suppose that all  t_{i}  that fall within an annotated segment are identical since they share the same label.<br>If we denote by  \text{seg}(t_{i})  the segment  t_{i}  belongs to and by  \text{label}(\text{seg}(t_{i}))  its label, we assign the value  \mathbf{S}_{ij}=1  if  \text{label}(\text{seg}(t_{i}))=\text{label}(\text{seg}(t_{j})) .
    - 位置：artifact parsed_53355b1b42fcca921adec00a chars:7222-7687
  - SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：https://arxiv.org/pdf/2211.08141
    - 引文：SSM-Net Loss.<br>We apply the same encoder  f^{\theta}  to each input  \mathbf{X}_{i} .<br>We then obtain the corresponding sequence of embeddings  \{\mathbf{e}^{\theta}_{i}\}_{i\in\{1\ldots T\}}=f^{\theta}(\{\mathbf{X}_{i}\}_{i\in\{1\ldots T\}}) .<br>We can then easily construct an estimated ssm,  \mathbf{\hat{S}}_{ij}^{\theta} , using a distance/similarity  g  function between all pairs of projections:
    - 位置：artifact parsed_53355b1b42fcca921adec00a chars:4918-5316

### card_28b108687a099190f7a11788 · Modelling Symbolic Music: Beyond the Piano Roll

- 查新点：NP-3
- 主要贡献：提出一种将复调音乐表示为单变量类别序列的方法，以便应用长短期记忆序列模型进行符号音乐概率建模；该表示允许给定的任意节奏结构，并通过基准数据集评估及移调数据增强改进模型表现。
- 相关性：0.58
- 置信度：0.96
- 来源：
  - Modelling Symbolic Music: Beyond the Piano Roll：https://arxiv.org/pdf/1606.01368
    - 引文：In this paper, we consider the problem of probabilistically modelling symbolic music data. We introduce a representation which reduces polyphonic music to a univariate categorical sequence. In this way, we are able to apply state of the art natural language processing techniques, namely the long short-term memory sequence model. The representation we employ permits arbitrary rhythmic structure, which we assume to be given. We show that our model is effective on four out of four piano roll based benchmark datasets. We further improve our model by augmenting our training data set with transpositions of the original pieces through all musical keys, thereby convincingly advancing the state of the art on these benchmark problems. We also fit models to music which is unconstrained in its
    - 位置：artifact abs_10ab7e8c9f694cd9276f6cdd chars:0-792
  - Modelling Symbolic Music: Beyond the Piano Roll：https://arxiv.org/pdf/1606.01368
    - 引文：rhythmic structure, discuss the properties of this model, and provide musical samples which are more sophisticated than previously possible with this class of recurrent neural network sequence models. We also provide our newly preprocessed data set of non piano-roll music data.
    - 位置：artifact abs_10ab7e8c9f694cd9276f6cdd chars:793-1071

### card_1121336f3de069a8fbefd917 · End-to-end Piano Performance-MIDI to Score Conversion with Transformers

- 查新点：NP-3
- 主要贡献：提出端到端Transformer序列到序列方法，将演奏MIDI转换为MusicXML乐谱，并设计紧凑、可扩展的复合token表示及多属性并行token流，以预测音符时值、节拍相关信息和乐谱细节。
- 相关性：0.78
- 置信度：0.94
- 来源：
  - End-to-end Piano Performance-MIDI to Score Conversion with Transformers：https://arxiv.org/pdf/2410.00210
    - 引文：measure boundaries and the musical grid.<br>Thus, we adopt a hybrid approach representing absolute positions using two tokens;  mo_{j}  encodes the note’s position relative to the start of the current measure, and  ml_{j}  stores the preceding measure’s length for the first note in each measure or is set to false otherwise.<br>Combined,  mo_{j}  and  ml_{j}  enable the reconstruction of absolute musical times, including correct bar lines and most time signatures.<br>During score creation, bar lines are used to split and tie notes crossing measure boundaries, recovering most ties, and rests are added to fill any gaps in voices.
    - 位置：artifact parsed_5a467d3950f75eba1b0fffc5 chars:11775-12400
  - End-to-end Piano Performance-MIDI to Score Conversion with Transformers：https://arxiv.org/pdf/2410.00210
    - 引文：We introduce a compact and extensible tokenization scheme for P-MIDI and MusicXML data, allowing the backbone model to directly translate tokenized P-MIDI into MusicXML tokens and enabling the generation of detailed score features such as ornaments.
    - 位置：artifact parsed_5a467d3950f75eba1b0fffc5 chars:5532-5781

### card_3a878b50096960dfa0f45299 · Learning Hierarchical Metrical Structure Beyond Measures

- 查新点：NP-3
- 主要贡献：提出TCN-CRF模型，从节拍量化的符号乐谱中自动预测从强拍到乐段的四层层级节拍结构，并标注RWC-POP MIDI数据集用于训练和评估。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Learning Hierarchical Metrical Structure Beyond Measures：https://arxiv.org/pdf/2209.10259
    - 引文：Music contains hierarchical structures beyond beats and measures. While hierarchical structure annotations are helpful for music information retrieval and computer musicology, such annotations are scarce in current digital music databases. In this paper, we explore a data-driven approach to automatically extract hierarchical metrical structures from scores. We propose a new model with a Temporal Convolutional Network-Conditional Random Field (TCN-CRF) architecture. Given a symbolic music score, our model takes in an arbitrary number of voices in a beat-quantized form, and predicts a 4-level hierarchical metrical structure from downbeat-level to section-level. We also annotate a dataset using RWC-POP MIDI files to facilitate training and evaluation. We show by experiments that the proposed
    - 位置：artifact abs_cf3ced37930b4a531ffe8cff chars:0-799
  - Learning Hierarchical Metrical Structure Beyond Measures：https://arxiv.org/pdf/2209.10259
    - 引文：method performs better than the rule-based approach under different orchestration settings. We also perform some simple musicological analysis on the model predictions. All demos, datasets and pre-trained models are publicly available on Github.
    - 位置：artifact abs_cf3ced37930b4a531ffe8cff chars:800-1045

### card_9a20eb209240d2eb98aa5683 · Structure-informed Positional Encoding for Music Generation

- 查新点：NP-3
- 主要贡献：提出 StructurePE 音乐生成位置编码框架，设计绝对、相对及非平稳相对三种变体，将从输入中非平凡获取的多层级音乐结构信息用于 Transformer，并在符号音乐生成任务上进行评估。
- 相关性：0.82
- 置信度：0.97
- 来源：
  - Structure-informed Positional Encoding for Music Generation：https://arxiv.org/pdf/2402.13301
    - 引文：First, we present a novel, structure-informed positional encoding framework called StructurePE. It comes in three flavours: Structure Absolute Positional Encoding (S-APE), Structure Relative Positional Encoding (S-RPE) and Structure Relative Positional Encoding with a nonstationary kernel (NS-RPE). Evaluating these variants on next-timestep prediction and accompaniment generation, we demonstrate that our methods outperform the baselines on music-focused metrics.
    - 位置：artifact parsed_b322dc0c36889f0a0ca62780 chars:3780-4246
  - Structure-informed Positional Encoding for Music Generation：https://arxiv.org/pdf/2402.13301
    - 引文：For StructurePE, we map each timestep  t  to its structural vector  \textbf{i}_{t}=[i_{t}^{s}]  where  s\in S=\{\texttt{tempo},\texttt{ section},\texttt{ chord},\\<br>\texttt{mpitch}\} .<br>This gives us a multi-dimensional, hierarchical positional vector, each of whose elements correspond to different aspects of musical structure. We propose three variants of StructurePE.
    - 位置：artifact parsed_b322dc0c36889f0a0ca62780 chars:6356-6725
  - Structure-informed Positional Encoding for Music Generation：https://arxiv.org/pdf/2402.13301
    - 引文：StructureAPE (S-APE)   Following the APE method [2], we use an embedding function to map each  i_{t}^{s}  to a vector and add these vectors to the input:
    - 位置：artifact parsed_b322dc0c36889f0a0ca62780 chars:6730-6883
  - Structure-informed Positional Encoding for Music Generation：https://arxiv.org/pdf/2402.13301
    - 引文：StructureRPE (S-RPE)   We take the RPE approach [14] and use the relative distance between  i_{t}^{s}  and  i_{t^{\prime}}^{s}  for all timesteps  t,t^{\prime} . The distances are embedded as vectors and incorporated directly into the attention matrix as follows:
    - 位置：artifact parsed_b322dc0c36889f0a0ca62780 chars:7127-7390

### card_caddd8ed9773f89a467402f6 · Symphony Generation with Permutation Invariant Language Model

- 查新点：NP-3
- 主要贡献：提出面向交响乐生成的多轨、多乐器可重复（MMR）表示及三维位置嵌入，以处理音乐序列中的半置换不变性；同时提出 Music BPE、联合乐器分类训练方案，并构建交响乐数据集。
- 相关性：0.84
- 置信度：0.96
- 来源：
  - Symphony Generation with Permutation Invariant Language Model：https://arxiv.org/pdf/2205.05448
    - 引文：Transformer [19] is the most used backbone for language model, which is designed permutation invariant: if the positional encoding is not added, disrupting the order of the inputs will yield the same output, for transformer model treats inputs as a set during self-attention. Therefore, considering this property of Transformer, we design a particular 3-D positional embedding to represent such a semi-permutation invariant feature as shown in Fig. 3. Event tokens follow a semi-permutation variant order on both the measure order and the note order axes. For example, notes played on the same position share the same note positional embedding. In contrast, the track axis is entirely permutation invariant since we only need track embeddings to differentiate tracks other than a sequential order.
    - 位置：artifact parsed_b81efd22e66ae7e23a811529 chars:18974-19771
  - Symphony Generation with Permutation Invariant Language Model：https://arxiv.org/pdf/2205.05448
    - 引文：We use the red curves to illustrate the musical moving trajectory of event tokens to better understand how we compress the spatial and structural sequence of the event tokens into one dimension and send them to the model. At last, we add all constructed embeddings vertically as the model input. To address the extraordinarily long symbolic music sequences challenge, we employ the linear transformer [20] as the backbone of our model to satisfy the length constraint. The model follows a decoder-only fashion, and we design different feed-forward heads for four attributes of musical events, which are Instrument, Track, Duration, and Event tokens as shown in Fig. 3.
    - 位置：artifact parsed_b81efd22e66ae7e23a811529 chars:19772-20440

### card_ed46871b46293acc16be8891 · Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation

- 查新点：NP-3
- 主要贡献：提出统一的核方法框架来分析基于随机傅里叶特征与旋转矩阵的高效位置编码，并提出 RoPEPool；通过符号音乐旋律和声任务比较不同位置编码及结构先验，报告 RoPEPool 配合信息丰富的结构先验表现最佳。
- 相关性：0.66
- 置信度：0.98
- 来源：
  - Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation：https://arxiv.org/pdf/2504.05364
    - 引文：First, we unify RFF-based PEs and rotation-based PEs into a common framework based on a canonical form of PE-enriched linear attention. We characterize this canonical form as a tensor product kernel operating on two spaces: one encoding similarity in terms of content and the other encoding similarity in terms of context. By studying the context similarity kernels produced by RoPE and F-StrIPE, we make it possible to compare the forms of attention they induce.
    - 位置：artifact parsed_72fe06d4911518dc63a1432d chars:5011-5474
  - Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation：https://arxiv.org/pdf/2504.05364
    - 引文：Second, we introduce a novel offshoot of RoPE, called RoPEPool, which, unlike RoPE and F-StrIPE, is capable of extracting causal relationships from temporal data. We do this by framing PE-enriched attention as feature transforms applied to queries and keys and outline the feature transforms corresponding to RoPE and F-StrIPE. We find that F-StrIPE relies on the cross-dimension independence property to use pooling on its feature transform, while RoPE approximates attention by using its feature transform without pooling. We use this insight to combine RoPE’s feature transform with the pooling operation to induce cross-dimension interactions, yielding RoPEPool. We use a synthetic dataset to illustrate the rich relationship between content similarity and context similarity in RoPEPool.
    - 位置：artifact parsed_72fe06d4911518dc63a1432d chars:5479-6271
  - Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation：https://arxiv.org/pdf/2504.05364
    - 引文：Third, we provide new insights to explain why rich contextual information in positional encoding leads to better performance. We probe this idea empirically with an application to symbolic music generation. In particular, we use the melody harmonization task to comparatively assess the performance of RoPE, F-StrIPE and RoPEPool on different types of contextual information. We find that RoPEPool with highly-informative structural priors performs the best on our chosen task. We make our notion of the content-context interaction precise by computing the mutual information between the content and the context under different types of contextual information. We show that performance correlates strongly with mutual information and we provide a phenomenological analysis of how the performance of
    - 位置：artifact parsed_72fe06d4911518dc63a1432d chars:6276-7074

### card_11e4906a66ca9b987b8f823c · F-StrIPE: Fast Structure-Informed Positional Encoding for Symbolic Music Generation

- 查新点：NP-3
- 主要贡献：提出 F-StrIPE，一种在线性复杂度下工作的结构信息位置编码方案；利用基于随机特征的核近似技术，并将其描述为随机位置编码（SPE）的推广。论文以符号音乐旋律和声任务展示其经验效果。
- 相关性：0.78
- 置信度：0.96
- 来源：
  - F-StrIPE: Fast Structure-Informed Positional Encoding for Symbolic Music Generation：https://arxiv.org/pdf/2502.10491
    - 引文：While music remains a challenging domain for generative models like Transformers, recent progress has been made by exploiting suitable musically-informed priors. One technique to leverage information about musical structure in Transformers is inserting such knowledge into the positional encoding (PE) module. However, Transformers carry a quadratic cost in sequence length. In this paper, we propose F-StrIPE, a structure-informed PE scheme that works in linear complexity. Using existing kernel approximation techniques based on random features, we show that F-StrIPE is a generalization of Stochastic Positional Encoding (SPE). We illustrate the empirical merits of F-StrIPE using melody harmonization for symbolic music.
    - 位置：artifact abs_a335fa663eec7107a9a572fa chars:0-724

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 2 | 有证据 |
| NP-3 | 7 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 3 |
| NP-3 | T-1 | completed | 0 |
| NP-3 | T-R2-COUNT-1 | partial | 6 |
| NP-2 | T-R2-SEMANTIC-1 | completed | 1 |
| NP-3 | T-R2-QUERY-1 | partial | 8 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 25 | 25 | 51 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 20 |
| Validator 通过卡 | 16 |
| 最终 accepted 卡 | 16 |
| 拒绝记录 | 4 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_6921cfd2351ff038e628e4ff | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_6c9799b66a5cd3b08e242dc9 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_18f480d2b99b0c44ac9a1346 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_1bec23b3697b37e3b95a18b6 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有剩余卡片均未确认或否定目标所述的三项具体注意力特征：相关材料分别涉及显式音乐结构规划、符号表示对齐、和声表征干预、结构化生成上下文、滑动窗口建模及结构保留等，但已读证据没有说明结构相关小节的 token 级注意力范围、其他小节总结 token 的使用方式，或两类注意力的组合分工。多篇文献分别涉及音乐结构或长序列建模，不能据此推断其披露了目标机制，也不能将材料未提及视为已证实差异。因此目前无法判断该查新点是否新颖；关键缺口是相关文献模型架构与注意力实现的直接证据。 | semantic_evidence | 0 | 24 |
| NP-2 | insufficient_evidence | — | 现有两篇参考文献均为相似度矩阵用于音乐结构分析提供了部分依据，但单卡判断未确认其专门以相似度统计探究重复结构；更未确认依据统计结果定位结构相关小节，并将这些小节直接设为细粒度注意力对象。两篇文献分别涉及的相似度建模与结构分析不能据此推定目标主张的完整机制已被单篇披露，也不能将材料未提及视为已证实差异。因此，关键特征及其组合仍无法裁定。 | semantic_evidence | 0 | 4 |
| NP-3 | insufficient_evidence | — | 现有保留卡片中，部分文献明确采用小节或其他音乐结构信息表达时序/位置，另有文献以结构标签替代通常的序列位置索引；但这些判断均未确认目标所要求的小节与节拍信息组合。关于分别构造小节、节拍嵌入，与 token 嵌入拼接并经线性层映射的关键流程，各卡片均为 unknown，不能据此认定为已证实差异或相同。现有材料也未显示任何一篇参考文献披露目标主张的完整特征组合；由于关键融合机制尚未核实，无法据此作出新颖性裁定。 | semantic_evidence | 0 | 36 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_ba6caa222963fc15d0fe0098 | completed | partially_usable | 已读材料较充分地说明该文献采用显式、时间对齐的 MusicLayout 规划表示，并先生成布局、再以布局为条件生成音频 token；还描述了布局中的小节/段落、重复与变化等结构信息及相关实验。因此可用于比较其音乐长程结构规划与布局条件生成机制。但已读正文没有说明按结构相关小节实施 token 级注意力、对其他小节仅访问总结 token，或组合两类注意力的机制；这些注意力特征仍无法据此判断。 |
| card_2d5d8990303fca0c614612e6 | completed | partially_usable | 已读摘要及正文片段可确认该文提出并采用 MIDI 符号监督与 DiT 中间表示对齐，并说明了符号目标构造、对齐层和训练区间等机制；这些材料可用于比较其表征对齐训练方案。已读内容未披露按小节划分的细、粗粒度注意力，也未说明token对结构相关小节或其他小节总结信息的注意力连接方式，因此这些注意力特征仍无法判断。 |
| card_81b7f01c96cd33b1ab06bfda | completed | partially_usable | 已读摘要及正文片段可确认该文研究 Aria 符号音乐 Transformer 的和声表征、因果干预与潜在方向控制；正文描述了对残差流表示进行 activation patching 和 steering，并报告其对和声输出的影响。已读材料没有说明按小节划分的细、粗粒度注意力、对结构相关小节进行 token 级注意力或以其他小节总结 token 代替完整 token 注意力，因此这些注意力机制及其组合关系无法据此判断。 |
| card_0ce8d5589924f1a7d757d3fa | completed | partially_usable | 已读摘要及正文多个部分，足以确认该文献采用 ABC-CoT 中间编曲计划，并将其作为音乐 token 生成的条件；正文还说明计划包含和弦、节拍、拍号、小节数、调性及旋律等结构信息。已读材料未披露按结构相关小节进行细粒度 token 注意力、对其他小节仅关注总结 token 的粗粒度注意力，亦未说明两类注意力的组合机制。因此可用于比较显式音乐规划与结构化生成上下文，但不足以确认所列小节级注意力特征。 |
| card_1e9c70e947f2c82832db9311 | completed | partially_usable | 已读摘要及正文片段可确认该文研究音乐语义 codec，采用冻结的 SSL 语义编码器、声学 RVQ 流及滑动窗口 Transformer，并说明其目标是分解语义与声学内容、重建波形。正文片段未披露针对结构相关小节与其他小节分别执行细、粗粒度注意力的机制；虽提及长序列上的有界复杂度滑动窗口 Transformer，但不足以确认其注意力对象、总结 token 或两类关联的组合方式。 |
| card_27e3f9a1d03b09b7145cbe67 | completed | partially_usable | 已读材料为 MusiChat 摘要，能够有限确认其将歌词对齐的音乐结构生成与表现性表层实现分离，并支持结构保留编辑；但摘要未说明细粒度/粗粒度注意力、按小节选择注意范围或总结token机制，因此不足以判断这些具体注意力特征。 |
| card_9d3945c3c6ff48148c0ea8e2 | completed | partially_usable | 已读材料为 FlowSonic 摘要，确认其通过确定性反演并复用交叉注意力表示保留音乐结构，且采用高阶 ODE 求解器改善数值稳定性。摘要未说明按小节划分的细粒度/粗粒度注意力、总结 token 的使用方式，或两类注意力如何分工，因此只能用于比较其任务与结构保留背景，不能确认相关注意力机制。 |
| card_3aa3b7796e59704f1e9c87e7 | completed | usable | 已读摘要及方法正文说明，该文以音频时间片段的成对相似度构造自相似矩阵，并以标注片段标签形成的矩阵监督学习；再从矩阵估计新颖度分数以检测片段边界。正文也说明自注意力用于让特征表示依赖曲目上下文。材料可支持对相似度矩阵、重复假设及边界检测机制作有限比较，但未确认其专门以相似度统计分析重复结构，也未见据此定位小节并将这些小节作为细粒度注意力对象的机制；本判断仅限已读部分。 |
| card_42f45ee87a21c9ba87301e88 | completed | partially_usable | 已读摘要及方法正文确认，SSM-Net以编码器生成的嵌入对之间的余弦相似度构造自相似矩阵，并以标注片段标签生成的真实矩阵作为训练目标；这为相似性建模及音乐结构分析提供了有限比较依据。但已读材料未确认其将相似度统计用于分析重复结构，也未确认据此定位结构相关小节或将这些小节直接作为细粒度注意力对象。 |
| card_28b108687a099190f7a11788 | completed | partially_usable | 已读摘要及正文片段显示，该文将复调音乐转为按时间及同起音时音高排序的单变量序列，并以起音、结束时间、时间间隔等变量表示节奏；其模型以给定节奏结构为条件，支持非均匀、复杂节奏。已读材料未确认以小节和节拍信息取代序列绝对位置，也未显示分别构造小节、节拍嵌入并与token嵌入拼接后线性映射的机制。 |
| card_1121336f3de069a8fbefd917 | completed | usable | 已读材料可用于有限比较：该文将乐谱起音表示为相对当前小节起点的位置，并以小节长度辅助重建绝对音乐时间；同时说明其模型对各属性token流分别嵌入，再求和并经LayerNorm形成共享嵌入。材料未说明节拍embedding与token embedding拼接后经线性层映射的机制；其小节相关信息属于输出token化方案，不能据此确认目标特征所述的完整位置表示结构。 |
| card_3a878b50096960dfa0f45299 | completed | partially_usable | 已读摘要及正文片段可确认该文研究从节拍量化的符号乐谱预测层级节拍结构，并具体描述了以钢琴卷帘和起音卷帘为输入的TCN、按下拍位置预测层级标签，以及CRF解码机制。这些材料可用于有限比较其节拍结构建模方式；但未见以小节和节拍embedding与token embedding拼接、再经线性层形成token表示的机制。 |
| card_9a20eb209240d2eb98aa5683 | completed | usable | 已读材料包括摘要及论文方法、实验和结论部分，可用于比较其音乐结构位置编码的结构信息来源及注入方式。正文说明每个时间步的结构向量由 tempo、section、chord、melody 等标签构成；绝对变体将结构索引嵌入后加到输入，相对变体则将结构索引差异嵌入注意力矩阵。材料未确认以小节和节拍作为该方法的位置依据，也未显示小节、节拍表示与token表示拼接后经线性层映射的机制；其中提及的 bar/position 属于对 PopMAG 的背景介绍，不能据此归为本文方法。 |
| card_caddd8ed9773f89a467402f6 | completed | usable | 已读材料包括摘要、相关工作及方法部分，足以有限比较该文的音乐时序结构表示：文中以小节标记和小节内位置标记组织事件，并在三维位置嵌入中编码小节顺序、音符位置及轨道属性；同时明确称将构造的嵌入相加作为模型输入。材料未确认其分别形成小节与节拍 embedding，也未描述与 token embedding 拼接后经线性层映射的机制；因此对该具体融合流程不能作肯定或否定判断。 |
| card_ed46871b46293acc16be8891 | completed | usable | 已读材料可用于有限比较：该文献明确讨论以时间索引或多分辨率结构标签构造位置编码，并在音乐生成任务中评估结构信息；其中 F-StrIPE 将通常的时间索引替换为结构标签向量，但已读内容未确认这些标签具体是小节与节拍，也未披露分别形成小节、节拍 embedding 后与 token embedding 拼接并经线性层映射的输入表示流程。 |
| card_11e4906a66ca9b987b8f823c | completed | usable | 已读摘要及正文片段确认，F-StrIPE 将结构标签作为位置索引输入位置编码，并可使用多个结构层级；实验中包含 phrase（measure）层级。材料未确认其使用小节与节拍两类信息，也未披露分别形成小节、节拍 embedding 后与 token embedding 拼接并经线性层映射的流程。 |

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
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-3；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |
| — | NP-3；— | coverage.no_match | Task-level supplement trigger: coverage.no_match; no novelty verdict is implied. | incomplete | replan_query |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-R2-COUNT-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-R2-SEMANTIC-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| provider.request | NP-3；T-R2-QUERY-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| harness.finalize | NP-3；T-R2-COUNT-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| harness.finalize | NP-3；T-R2-QUERY-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | NP-3；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-1 | review.missing_features | stop | not_requested | — | An explicit execution budget denial prevents automatic continuation. |
| 1 | NP-2 | review.missing_features | research_gap | planned | T-R2-SEMANTIC-1 | Reviewer 明确指出现有材料尚不能判断是否有单篇文献披露完整机制：相似度统计是否专用于分析音乐重复结构、是否据此确定结构相关小节，以及这些小节是否直接构成细粒度注意力范围。已核对的两篇相关文献分别涉及自相似矩阵与音乐结构分析，但现有证据未确认上述关键组合；这属于语义证据缺口，而非检索执行失败或零候选。补充调研应针对原文方法描述核验这些缺失特征及其在单篇文献中的组合披露，与既有尝试侧重自相似矩阵学习、边界检测或一般结构分析有所区别。 |
| 1 | NP-3 | evidence.missing | research_gap | planned | T-R2-COUNT-1 | NP-3 当前有效证据为0，低于所需1项，需补足至少1项能够支持或区分该查新点技术特征的有效证据。此前英文初检虽在 arXiv 成功执行多组查询，但均未产生候选；本次应拓展到更广泛的音乐信息检索与序列建模研究范围，重点核查以小节、节拍或其他音乐度量结构构造位置表示，并与token表示融合的既有方法，避免仅重复此前围绕特定短语和相近概念的检索。 |
| 1 | NP-3 | coverage.no_match | replan_query | planned | T-R2-QUERY-1 | 本点已有英文检索成功执行，但三个查询均返回零候选；因此需要调整检索方向，而不是将技术执行问题误判为语义证据缺口。既有查询集中于音乐语言模型/符号音乐建模与小节、节拍位置表示，以及层级或多尺度位置编码与嵌入的组合。下一轮应从更广的音乐序列时序表示与位置编码研究范围切入，考察以小节和节拍构造位置表示、与token表示融合并映射为最终表示的相关方法，以弥补当前零候选造成的证据空缺。 |
| 2 | NP-1 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-2 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |
| 2 | NP-3 | review.missing_features | stop | not_requested | — | Configured round limit reached; unresolved evidence remains unresolved. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 比较证据不足，尚不能作出新颖性判断

提出面向音乐长序列生成的细-粗粒度注意力机制FC-Attention：对结构相关小节进行细粒度token级注意力，对其他小节仅关注其总结token，以兼顾音乐结构信息建模与注意力计算、存储开销控制。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有剩余卡片均未确认或否定目标所述的三项具体注意力特征：相关材料分别涉及显式音乐结构规划、符号表示对齐、和声表征干预、结构化生成上下文、滑动窗口建模及结构保留等，但已读证据没有说明结构相关小节的 token 级注意力范围、其他小节总结 token 的使用方式，或两类注意力的组合分工。多篇文献分别涉及音乐结构或长序列建模，不能据此推断其披露了目标机制，也不能将材料未提及视为已证实差异。因此目前无法判断该查新点是否新颖；关键缺口是相关文献模型架构与注意力实现的直接证据。  
**置信度：** 0.98  
**报告摘要：** 已有研究从不同路径处理音乐生成中的长程结构：MusicLayout以显式布局规划并条件化生成音频，StepAudio 3 Music以ABC-CoT编排计划提供结构上下文，MuSeC则采用滑动窗口Transformer控制长序列复杂度；另有研究关注符号监督与和声表征控制。它们与本查新点同样涉及音乐结构或长序列建模，但现有材料未能确认结构相关小节的token级注意力范围、其他小节总结token的使用，以及细粗粒度注意力的组合分工。因此目前尚不能据此判断该具体注意力机制的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_b17863388b95b2396a5cf804：已读材料较充分地说明该文献采用显式、时间对齐的 MusicLayout 规划表示，并先生成布局、再以布局为条件生成音频 token；还描述了布局中的小节/段落、重复与变化等结构信息及相关实验。因此可用于比较其音乐长程结构规划与布局条件生成机制。但已读正文没有说明按结构相关小节实施 token 级注意力、对其他小节仅访问总结 token，或组合两类注意力的机制；这些注意力特征仍无法据此判断。
F1：已读正文说明模型先序列化 MusicLayout，再生成以布局为条件的音频 token；布局描述时间对齐的音乐段落及其结构关系，但未说明 token 对结构相关小节全部 token 的直接注意力机制，故无法确认该特征。
F2：正文确认布局作为音频 token 生成的条件信息，但没有说明其他小节的总结 token 如何形成或被注意力访问，也未描述排除这些小节全部 token 的粗粒度注意力，故无法判断该特征。
F3：已读材料描述的是布局规划与布局条件化音频生成，并未披露细、粗粒度注意力的组合及其分别建模结构关联和其他上下文的机制，因此无法确认该组合特征。 (cards: card_ba6caa222963fc15d0fe0098)
  - wrk_c666ddca6b1ddcae6a834df8：已读摘要及正文片段可确认该文提出并采用 MIDI 符号监督与 DiT 中间表示对齐，并说明了符号目标构造、对齐层和训练区间等机制；这些材料可用于比较其表征对齐训练方案。已读内容未披露按小节划分的细、粗粒度注意力，也未说明token对结构相关小节或其他小节总结信息的注意力连接方式，因此这些注意力特征仍无法判断。
F1：已读正文描述的是将 AMT 生成的符号目标与 DiT 中间表示对齐，并给出投影器及对齐损失；未说明token直接关注结构相关小节全部token的注意力机制，故无法确认该特征。
F2：已读正文说明符号目标的表示形式及训练时的表示对齐，但未说明token仅关注其他小节总结信息、而非其全部token的粗粒度注意力机制，故无法确认该特征。
F3：已读正文确认该文组合流匹配目标与符号表示对齐目标进行训练，但未披露细、粗粒度注意力及其分别建模结构关联和其他上下文的机制，故无法判断该组合特征。 (cards: card_2d5d8990303fca0c614612e6)
  - wrk_837d4e339a1e6c496d22a6ce：已读摘要及正文片段可确认该文研究 Aria 符号音乐 Transformer 的和声表征、因果干预与潜在方向控制；正文描述了对残差流表示进行 activation patching 和 steering，并报告其对和声输出的影响。已读材料没有说明按小节划分的细、粗粒度注意力、对结构相关小节进行 token 级注意力或以其他小节总结 token 代替完整 token 注意力，因此这些注意力机制及其组合关系无法据此判断。
F1：已读正文描述的是残差流表示的因果替换与潜在方向干预，并未说明 token 对结构相关小节全部 token 的注意力机制；该特征的注意力连接方式及必要条件无法确认。
F2：已读正文涉及隐藏状态和残差流的探测、干预及生成控制，但没有描述 token 关注其他小节总结信息、而非其全部 token 的粗粒度注意力；该机制无法确认。
F3：已读材料确认该文分析和声表征并通过表示干预控制和声输出，但未说明细、粗粒度注意力的组合，也未说明两者分别建模结构相关关联与其他上下文；组合机制无法确认。 (cards: card_81b7f01c96cd33b1ab06bfda)
  - wrk_184a1dbc4cc31977461a6d2b：已读摘要及正文多个部分，足以确认该文献采用 ABC-CoT 中间编曲计划，并将其作为音乐 token 生成的条件；正文还说明计划包含和弦、节拍、拍号、小节数、调性及旋律等结构信息。已读材料未披露按结构相关小节进行细粒度 token 注意力、对其他小节仅关注总结 token 的粗粒度注意力，亦未说明两类注意力的组合机制。因此可用于比较显式音乐规划与结构化生成上下文，但不足以确认所列小节级注意力特征。
F1：正文说明 ABC-CoT 计划包含小节结构，并在计划后以其为条件预测音乐 token；但未说明 token 是否直接关注结构相关小节的全部 token，也未给出相应注意力机制，故无法确认该特征。
F2：正文确认 ABC-CoT 作为结构化计划进入生成上下文，但没有说明其他小节是否以总结 token 表示或仅对总结 token 进行注意力；该粗粒度机制无法确认。
F3：正文披露了 ABC-CoT 计划与音乐 token 生成的条件关系，可确认其使用结构化音乐上下文；但未披露细、粗粒度注意力及其分别建模不同关联的组合方式，故整体机制无法判断。 (cards: card_0ce8d5589924f1a7d757d3fa)
  - wrk_97b75cdbbdfb502c77b77893：已读摘要及正文片段可确认该文研究音乐语义 codec，采用冻结的 SSL 语义编码器、声学 RVQ 流及滑动窗口 Transformer，并说明其目标是分解语义与声学内容、重建波形。正文片段未披露针对结构相关小节与其他小节分别执行细、粗粒度注意力的机制；虽提及长序列上的有界复杂度滑动窗口 Transformer，但不足以确认其注意力对象、总结 token 或两类关联的组合方式。
F1：正文称声学流使用滑动窗口 Transformer 以在长音乐序列上限制复杂度，但未说明 token 是否直接关注结构相关小节的全部 token，也未给出该注意力范围的必要条件，故无法确认该特征。
F2：已读正文仅说明滑动窗口 Transformer 和语义、声学 token 流，未说明其他小节是否以总结 token 供注意，也未确认其取代对全部 token 的关注，故无法判断该机制。
F3：正文描述语义与声学内容的分流及滑动窗口建模，但没有披露细、粗粒度注意力的组合，也未说明分别建模结构相关关联和其他上下文，因此该组合关系无法确认。 (cards: card_1e9c70e947f2c82832db9311)
  - wrk_e40f509b0b9d233421656495：已读材料为 MusiChat 摘要，能够有限确认其将歌词对齐的音乐结构生成与表现性表层实现分离，并支持结构保留编辑；但摘要未说明细粒度/粗粒度注意力、按小节选择注意范围或总结token机制，因此不足以判断这些具体注意力特征。
F1：摘要说明的是结构生成与表层实现的分层框架，没有交代token是否直接关注结构相关小节的全部token；该注意力机制及其必要条件无法确认。
F2：摘要提及结构保留编辑和记忆增强架构，但未说明其他小节是否以总结token而非全部token参与注意；粗粒度注意力机制无法确认。
F3：摘要确认了结构生成与表层实现的分离，但没有说明细、粗粒度注意力的组合，也未说明其分别建模结构关联与其他上下文；该组合机制无法确认。 (cards: card_27e3f9a1d03b09b7145cbe67)
  - wrk_04c6c0e8f55f92c807915efc：已读材料为 FlowSonic 摘要，确认其通过确定性反演并复用交叉注意力表示保留音乐结构，且采用高阶 ODE 求解器改善数值稳定性。摘要未说明按小节划分的细粒度/粗粒度注意力、总结 token 的使用方式，或两类注意力如何分工，因此只能用于比较其任务与结构保留背景，不能确认相关注意力机制。
F1：摘要说明该文通过复用反演期间提取的交叉注意力表示保留音乐结构，但未说明 token 是否直接关注结构相关小节的全部 token，故无法确认该细粒度机制。
F2：摘要提及交叉注意力表示复用，却未说明其他小节是否以总结信息而非全部 token 参与注意力，因此无法确认该粗粒度机制。
F3：摘要确认结构保留与交叉注意力表示复用，但未披露细、粗粒度注意力的组合及其分别建模结构关联和其他上下文的机制，故无法判断该组合特征。 (cards: card_9d3945c3c6ff48148c0ea8e2)

**原文核验证据：**
  - rev_ev_5f25e3da9b32fe22a4cc18bd · wrk_b17863388b95b2396a5cf804 · parsed_945d5e4e3f7c492ad071051f [0, 8000): 
MusicLayout: Explicit Structural Planning

for Controllable Text-to-Music Generation



Shuyu Li

Affiliation: College of Artificial Intelligence, Zhejiang University

Email: lsyxary@zju.edu.cn

  
Kejun Zhang
††thanks: Corresponding author.
Affiliation: College of Artificial Intelligence, Zhejiang University

Affiliation: Innovation Center of Yangtze River Delta, Zhejiang University

Email: zhangkejun@zju.edu.cn

  
Jiahe Lei

Affiliation: The Chinese University of Hong Kong

Email: shuleiji@zju.edu.cn

  
Shulei Ji

Affiliation: College of Computer Science and Technology, Zhejiang University

Affiliation: Innovation Center of Yangtze River Delta, Zhejiang University

Email: yujx@zju.edu.cn

  
Zihao Wang

Affiliation: College of Computer Science and Technology, Zhejiang University

Affiliation: Shandong University

Email: 3240100265@zju.edu.cn

  
Jiaxing Yu

Affiliation: College of Artificial Intelligence, Zhejiang University

Email: 1155261729@ee.cuhk.edu.hk

  
Wanying Wu

Affiliation: Chu Kochen Honors College, Zhejiang University

Email: carlwang1212@gmail.com

  
Lei Wang

Affiliation: Ant Group

Email: thirtyking@163.com



Abstract

    
Text-to-music generation has advanced rapidly, but current systems still rely primarily on global text prompts, leaving the structural organization of generated music implicit and difficult to inspect, control, or revise before audio generation. To address this issue, we introduce MusicLayout, an explicit intermediate representation for controlling musical structure in text-to-music generation. MusicLayout describes a musical piece as a time-aligned layout of sections, textures, repetitions, variations, and instrument-level arrangements, serving as an interpretable planning layer between textual intent and the generated music. We integrate MusicLayout into a text-to-music framework built on a unified autoregressive formulation, where the model first generates a MusicLayout representation and subsequently predicts audio tokens conditioned on this representation within a single sequence. The resulting MusicLayout can be inspected and modified prior to audio generation, providing a mechanism for layout-level structural control. We evaluate MusicLayout through layout-conditioned generation, layout manipulation experiments, and matched-data ablations, providing evidence that explicit layout planning can improve long-range structural organization and support layout-level control. We have released the implementation as open source on GitHub at https://github.com/XaryLee/MusicLayout.

  



1 Introduction



Recent text-to-music models have advanced substantially in fidelity,
semantic alignment, musicality, and efficiency [19]. They
typically generate discrete audio tokens autoregressively or synthesize
continuous and compressed representations with diffusion models
[1, 4, 20]. Recent
systems further support long-form generation and combine language-model (LM)
reasoning with diffusion-based acoustic synthesis
[10, 13].




Despite these advances, most systems rely on global text prompts and leave
musical planning implicit. A prompt can describe genre, mood,
instrumentation, or tempo, but cannot precisely specify how sections are
organized, materials recur or vary, textures evolve, or instruments enter
and leave. Existing controllable methods add melody, chords, drums,
dynamics, symbolic lead sheets, or semantic representations
[39, 26, 34, 2, 13]. These
controls are often limited to individual attributes, require additional
musical inputs, or remain implicit. They do not expose a unified,
time-aligned representation for specifying the organization and arrangement
of an entire piece.




Explicit planning representations improve controllability and
interpretability in image generation by exposing high-level organization
before content. PlanGen [14], for example, generates spatial
layout tokens before image tokens in one autoregressive sequence. For music,
this principle could improve long-range structural organization and
controllability. Transferring it requires representing organization along
time rather than space.




Focusing on instrumental music, we introduce
MusicLayout, an explicit intermediate representation for planning
musical structure in audio language models. It describes
section transitions, repetitions and variations, texture changes, and
instrument participation along a shared timeline. As illustrated in
Figure 1, given a text prompt, our model generates a
MusicLayout representation and subsequently predicts audio tokens conditioned
on it within a single sequence. This makes structural
planning inspectable before synthesis and supplies audio generation with an
explicit description of how the music should unfold. Experiments on
layout conditioning and manipulation provide evidence that MusicLayout can
improve structural organization and support layout-level control.



 Refer to caption 
Figure 1: Conventional autoregressive LM-based text-to-audio generation (top)
and our explicit-planning framework (bottom). Our LM generates MusicLayout
tokens and then discrete audio tokens, labeled audio codes in the figure,
within one sequence. A frozen decoder renders the audio tokens into music.
The abbreviated rewrite selects the musical section at 49–55 seconds,
assigns it the chorus label, and sets its active instrument list to
drums. The <roles> tag delimits that list.


Our main contributions are summarized as follows:





• 

We propose MusicLayout, an explicit planning
representation for unified audio language models. It represents music
as a time-aligned layout of sections, repetitions, variations,
textures, and instrument arrangements, providing structured musical
plans beyond global textual prompts.




• 

We develop a unified autoregressive framework for
layout planning and audio generation, where a single model
first produces an explicit MusicLayout plan and then continues to
generate audio tokens conditioned on the preceding layout within a single
sequence. By making musical planning explicit, this framework
supports long-range structural organization and layout-level control.




• 

Through evaluations of layout-conditioned generation,
layout manipulation, and matched-data ablations, we provide evidence
that MusicLayout can serve as an interpretable planning interface and
improve long-range structural organization in text-to-music generation.










2 Related Work



2.1 Text-to-Music Generation



Autoregressive music models predict discrete audio tokens, as exemplified by
Jukebox, MusicLM, and MusicGen
[6, 1, 4].
Diffusion-based systems instead synthesize waveforms, spectrograms, or
compressed latents through iterative denoising
[16, 31, 23].
AudioLDM 2 and MeLoDy combine LM-based semantic modeling with diffusion
synthesis [20, 18]. Stable Audio 3 supports
efficient variable-length generation, while ACE-Step 1.5 uses a hybrid
architecture in which an LM performs high-level planning and a Diffusion
Transformer (DiT) realizes the audio [10, 13, 28]. Although
some systems incorporate high-level planning, temporal organization and
arrangement remain implicit or coarsely represented.






2.2 Controllable Text-to-Music Generation



Prior systems supplement global prompts with melody references, rhythm,
dynamics, chords, drums, or other symbolic and audio conditions
[1, 4, 39, 26, 34].
Seed-Music uses a symbolic lead-sheet pipeline [2]. ACE-Step 1.5 uses metadata and
song-blueprint planning, but its blueprint remains implicit in the learned
audio-token representations and is not exposed as an interpretable structural plan
[13]. Other methods use individual controls,
additional inputs, task-specific modules, or coarse metadata. MusicLayout
instead exposes sections, textures, repetitions, variations, and instrument
arrangements in an inspectable and adjustable time-aligned plan.








3 Methodology



We build our model upon ACE-Step 1.5, extending its LM to generate a
MusicLayout before pr
  - rev_ev_ab99f07afde9192db06dd010 · wrk_b17863388b95b2396a5cf804 · parsed_945d5e4e3f7c492ad071051f [8000, 16000): oducing layout-conditioned audio tokens. The original
audio tokenizer and DiT remain frozen, with the latter rendering the tokens
into a waveform.



 Refer to caption 
Figure 2: A MusicLayout example aligned to a shared timeline. Rows show sections,
material families, textures, variations, and instrument arrangements. Family
colors identify recurring material, and instrument entries give register,
density, and energy. Blanks denote inactivity. For readability, rhythm, light, and
strong abbreviate rhythm_driven, light_var, and
strong_var, respectively.


3.1 MusicLayout Representation



MusicLayout externalizes temporal musical organization as a structured,
human-readable sequence that bridges high-level structural intent and
audio-token generation. It follows three design principles: temporal
alignment, hierarchical organization, and controllability.




A MusicLayout combines piece-level structural relationships among musical
materials with time-aligned segments, each corresponding to one musical
section.
At the piece level, MusicLayout organizes recurring musical materials
and their relationships, including repetitions and variations across
sections. At the segment level, each segment is associated with a
time-aligned span and describes its section identity, texture evolution,
and instrument participation.
Its functional section label is selected from intro, verse,
prechorus, chorus, bridge, breakdown,
outro, transition, hook, solo, and
build.
Figure 2 illustrates these attributes along a
shared timeline.
MusicLayout is serialized as discrete tokens, allowing it to be directly
modeled by an autoregressive LM.




A family is a piece-local group of segments that share similar musical
material. Labels such as fam_0 and fam_1 identify families
only within the current piece. The same label may denote different musical
material in another piece. Each segment is marked
as unique, same, light_var, or
strong_var. These values indicate, respectively, that the segment
has no repeated family, closely repeats its family pattern, or departs from
that pattern to a smaller or larger degree. Thus, the family colors and the
variation row in Figure 2 jointly describe which
material returns and how much it changes.









Category
	


Meaning
	






layered
	


Coexisting lead and supporting layers
	




rhythm_driven
	


Rhythm-section-centered arrangement
	




melodic_front
	


Foregrounded melodic material
	




harmonic_bed
	


Sustained harmonic support
	




percussive
	


Percussion-centered material
	




build_up
	


Accumulating or intensifying layers
	




sparse_pulse
	


Sparse intermittent activity
	




lead_front
	


Foregrounded lead material
	




contrast
	


Deliberately contrasting texture
	




other
	


Cases outside the listed categories
	



Table 1: Texture categories in MusicLayout.


The texture field gives a coarse description of how a musical segment is
organized. Table 1 defines its vocabulary. Each
segment contains a <roles> block listing its active instruments.
Figures 1 and 2 use the
form instrument:register:density:energy,
for example drums:low:sparse:med.
The instrument field uses a predefined vocabulary of 25 categories. Each
instrument is followed by register
(low/mid/high), density
(sparse/med/dense), and energy
(low/med/high), encoding pitch range, activity, and
intensity, respectively.
Figure 1 abbreviates the edited field as drums.




We derived MusicLayout annotations from symbolic representations by extracting
temporal sections, repetitions, variations, textures, and instrument
arrangements. We rendered the symbolic music into audio and aligned each layout
with its audio and text prompt to form prompt–layout–audio training triples.






3.2 Unified Layout Planning and Audio Generation



Modeling.
Given conditioning context  c , the LM serializes MusicLayout sequence  l 
before audio-token sequence  a  within a single autoregressive sequence:




	
 y=[c,\texttt{<layout>},l,\texttt{</layout>},a]. 	
	
(1)	


where <layout> and </layout> delimit the planning region.
This ordering makes layout generation precede and condition audio-token
generation. The corresponding joint distribution factorizes as




	
 p(l,a\mid c)=p(l\mid c)p(a\mid c,l). 	
	
(2)	


Here,  p(l\mid c)  describes layout planning from the conditioning context,
while  p(a\mid c,l)  describes audio-token generation given the context and
layout.




Training.
We train the LM on two complementary next-token tasks. Layout planning trains
the model to generate  l  from  c . Layout-conditioned audio generation trains
it to predict  a  from  c  and a ground-truth (GT) MusicLayout:




	
 \begin{array}[]{rcl}\mathcal{L}_{\mathrm{plan}}&=&-\sum_{t}\log p(l_{t}\mid c,l_{<t}),\\
\mathcal{L}_{\mathrm{audio}}&=&-\sum_{i}\log p(a_{i}\mid c,l,a_{<i}).\end{array} 	
	
(3)	


We initially optimize layout planning to learn the MusicLayout schema and the
schema-specific special tokens used to mark its fields and boundaries. We then
alternate the tasks, applying the loss only to the
corresponding layout or audio target span. Only the LM is updated. The
pretrained audio tokenizer and DiT synthesis components remain frozen.




Inference and control.
In automatic inference, the LM generates a MusicLayout from the conditioning
context and then continues with audio tokens. Alternatively, the human-readable
layout can be inspected and adjusted before audio generation to change temporal
organization or instrument arrangement. The revised layout and original
context form the autoregressive prefix for audio-token generation, providing a
pre-synthesis interface for layout-level control.








4 Experiments



We evaluate generation, structural control, layout manipulation, ablations,
and subjective quality against representative text-to-music systems.
For our framework, we consider two layout conditions. In the reference-layout
condition, the model receives a MusicLayout derived from the target music. This
condition jointly tests whether MusicLayout captures the target’s musical
organization and whether the model can use it to control the structure of the
generated audio. In the generated-layout condition, the model predicts a layout
from the text prompt before generating audio, evaluating the complete
end-to-end text-to-music process.




4.1 Experimental Setup



Datasets.



We used three datasets with complementary roles. FreeMIDI [12]
provided the training data and a disjoint in-domain evaluation set.
MidiCaps [24] was used to evaluate generalization to
out-of-domain MIDI, while MuChin [38] provided an out-of-domain
evaluation on real audio. Their details are summarized in
Table 2.







Dataset	
Audio source	
Train	
Eval.	




FreeMIDI	
MIDI-synth.	
24,474	
2,719	


MidiCaps	
MIDI-synth.	
–	
1,040	


MuChin	
Real, separated accomp.	
–	
1,000	



Table 2: Datasets used in our experiments.


FreeMIDI.
We collected a subset of FreeMIDI and retained only pieces longer than 15 seconds.
For each remaining MIDI file, we extracted a MusicLayout and synthesized its
audio, forming a layout–audio pair. We then
provided the audio to MOSS-Music [27], an audio-understanding language model, to produce
the generation prompt, yielding aligned prompt–layout–audio triples.




MidiCaps.
MidiCaps already provides natural-language captions. We selected a subset with
a balanced distribution of style labels and removed MIDI files that overlap
with FreeMIDI. For each remaining piece, we extracted a layout and synthesized
audio from the MIDI, directly pairing both with its caption to form evaluation
triples.




MuChin.
MuChin contains vocal music with Chinese captions but no MIDI, and thus cannot
support the reference-layout condition. We used DeepSeek-V4-Flash [40] to translate the captions into
English and remove vocal-related descriptions. We further separated the
accompaniment from the vocals using a community-trained BS-RoFormer
model [22] and
used only the separated accompaniment for metr
  - rev_ev_09ab9b3e74c00f82ea848080 · wrk_b17863388b95b2396a5cf804 · parsed_945d5e4e3f7c492ad071051f [16000, 24000): ic computation. Generation
conditions that require an externally supplied layout—the
reference-layout and shuffled-layout-inference conditions—are not reported
on MuChin.






Compared systems.



We compared against MusicGen [4], ACE-Step 1.5 and
ACE-Step XL-Turbo [13], and Stable Audio 3 Medium
[10]. We evaluated our model under either the
generated-layout or the reference-layout condition. To control for the effect of additional
training data, we also finetuned ACE-Step 1.5 on the same data using the same LM
adaptation setup as our model. We denote this matched-data no-layout control as
ACE-Step 1.5-FT. It directly predicts audio from the conditioning context  c 
without MusicLayout tokens, serving as both the primary fair comparison for explicit layout planning and
the first step of the progressive ablation. Systems shared evaluation items,
prompts, and seeds when supported, and baselines used officially recommended
decoding settings. Systems without a layout representation
targeted each item’s reference duration.
For long-form MusicGen generation, we followed its
official continuation mechanism.
For our model, the generation
duration is instead determined by the end time of the conditioning layout. In
the generated-layout condition, this duration is therefore predicted by the
model rather than specified externally, whereas the reference-layout
condition matches the reference duration because its layout is derived from
the target music.






Evaluation protocol.



We report Fréchet Audio Distance (FAD) [30] for acoustic
distribution similarity, PaSST-KL [17] for sound-event
agreement, SSIM [37] for local time–frequency similarity,
and CLAPScore [7] for text–audio alignment.




For long-range structure, SCM Energy Distance
[5, 33] compares corpus-level structural
complexity distributions, while  F_{0.5}  and  F_{3.0}  acoustic-boundary
agreement [36] measure fine- and coarse-grained
transition alignment within each piece.
To examine how layout manipulation changes long-range organization, we also
visualize recurrence-based self-similarity matrices (SSMs), following the
structural visualization used in Stable Audio 2 and its underlying music
structure analysis method [9, 32].






Implementation details.



We finetuned ACE-Step 1.5’s 1.7B-parameter LM using six A800 GPUs, a
4,096-token context, and an effective batch size of 48. We selected the
checkpoint with the lowest development layout-to-audio loss. Layout and audio
decoding used
temperature/top- p  values of  0.8/0.95  and  0.9/0.95 .








4.2 Results



Overall Generation Performance






Dataset	
Group	
System	
FAD \downarrow 	
KL \downarrow 	
SSIM \uparrow 	
CLAP \uparrow 	
SCM \downarrow 	
 F_{0.5}  \uparrow 	
 F_{3.0}  \uparrow 	


FreeMIDI	
Baselines	
ACE-Step 1.5	
2.874	
0.789	
0.159	
0.284	
0.117	
0.637	
0.831	


	
	
ACE-Step XL-Turbo	
2.584	
0.734	
0.181	
0.300	
0.063	
0.619	
0.811	


	
	
MusicGen-Large	
3.706	
0.834	
0.189	
0.280	
0.375	
0.558	
0.757	


	
	
Stable Audio 3 Medium	
3.014	
0.838	
0.213	
0.378	
0.181	
0.616	
0.809	


	
Our model	
Reference layout	
2.610	
0.740	
0.183	
0.238	
0.054	
0.645	
0.838	


	
	
Generated layout	
2.495	
0.719	
0.153	
0.241	
0.206	
0.643	
0.834	


	
Matched-data	
ACE-Step 1.5-FT (no layout)	
3.345	
0.956	
0.154	
0.219	
0.380	
0.577	
0.739	


	
controls	
Shuffled-layout training	
2.756	
0.721	
0.153	
0.216	
0.100	
0.607	
0.810	


	
	
Shuffled-layout inference	
2.636	
0.779	
0.176	
0.230	
0.038	
0.642	
0.831	


MidiCaps	
Baselines	
ACE-Step 1.5	
2.526	
0.797	
0.152	
0.290	
0.110	
0.632	
0.828	


	
	
ACE-Step XL-Turbo	
3.036	
0.756	
0.174	
0.313	
0.100	
0.606	
0.801	


	
	
MusicGen-Large	
2.488	
0.825	
0.180	
0.258	
0.379	
0.545	
0.746	


	
	
Stable Audio 3 Medium	
2.123	
0.726	
0.229	
0.352	
0.315	
0.616	
0.812	


	
Our model	
Reference layout	
2.149	
0.712	
0.169	
0.305	
0.087	
0.635	
0.836	


	
	
Generated layout	
2.303	
0.699	
0.140	
0.287	
0.804	
0.630	
0.830	


	
Matched-data	
ACE-Step 1.5-FT (no layout)	
2.740	
0.877	
0.153	
0.234	
0.351	
0.560	
0.736	


	
controls	
Shuffled-layout training	
2.772	
0.734	
0.144	
0.267	
0.136	
0.599	
0.807	


	
	
Shuffled-layout inference	
2.192	
0.740	
0.165	
0.293	
0.117	
0.635	
0.834	


MuChin	
Baselines	
ACE-Step 1.5	
2.480	
0.685	
0.129	
0.289	
0.186	
0.588	
0.797	


	
	
ACE-Step XL-Turbo	
1.994	
0.617	
0.147	
0.317	
0.611	
0.566	
0.779	


	
	
MusicGen-Large	
3.279	
0.717	
0.156	
0.241	
0.215	
0.517	
0.756	


	
	
Stable Audio 3 Medium	
2.007	
0.662	
0.177	
0.365	
0.132	
0.573	
0.794	


	
Our model	
Generated layout	
3.456	
0.671	
0.116	
0.285	
0.655	
0.594	
0.809	


	
Matched-data	
ACE-Step 1.5-FT (no layout)	
3.124	
0.844	
0.123	
0.222	
1.458	
0.535	
0.726	


	
controls	
Shuffled-layout training	
3.714	
0.670	
0.120	
0.286	
0.626	
0.600	
0.820	



Table 3: Objective results. CLAP, KL, and SCM abbreviate CLAPScore, PaSST-KL,
and SCM Energy Distance. Bold and underline mark the first- and second-ranked
numerical values per dataset, with rounded ties bold. The three matched-data
controls remove MusicLayout or mismatch it in training or inference.


Table 3 summarizes the objective results. No single
system dominates all aspects of generation.
Our model with generated layouts records the lowest FAD and PaSST-KL on
FreeMIDI. On MidiCaps, it also records the lowest PaSST-KL, suggesting that
layout-conditioned generation can remain close to the reference acoustic-event
distribution despite out-of-domain MIDI captions. Its lower CLAPScore relative
to Stable Audio and ACE-Step XL-Turbo, however, shows that explicit planning
may not uniformly improve global text–audio correspondence.




The matched-data no-layout control provides a more direct test of the
contribution of explicit layout planning. It is weaker than the original
ACE-Step 1.5 on nearly all metrics. This degradation
likely reflects the training-data difference: the original model was trained
on high-quality real recordings, whereas our finetuning data consists of
MIDI-synthesized audio with lower audio quality and timbral fidelity, as well
as a different acoustic distribution. Since our model and this control share
the same finetuning data and LM adaptation setup, their comparison isolates
the effect of explicit layout planning. Relative to this control, the
reference-layout condition has more favorable values on all seven metrics for
FreeMIDI and MidiCaps. The generated-layout condition does so on six metrics
for FreeMIDI and five for MidiCaps and MuChin.
These
results show that explicit layout planning substantially improves generation under matched-data
conditions and can partly offset the limitations of weaker training audio.




Overall, our model is competitive on the two MIDI-derived datasets,
indicating that explicit layout planning contributes to overall music
generation performance. Its FAD, PaSST-KL, and SSIM results on MuChin are
less favorable, however. This difference likely arises from an acoustic-domain
shift: our model is trained on MIDI-synthesized instrumental audio, whereas
MuChin consists of accompaniments separated from real recordings.






Structural Control



The reference-layout condition records the highest boundary scores shown for
FreeMIDI, the highest MidiCaps  F_{3.0} , and a tie for the highest MidiCaps
 F_{0.5} .
Because the reference layouts are derived from the target music, these results
provide evidence that MusicLayout captures target organization and that
conditioning on it can guide corresponding structure in the generated audio.




With model-generated layouts, our model also shows strong structural
organization without access to the target-derived layout used in the
reference-layout condition. On FreeMIDI, both boundary scores are numerically
above all baselines. On MidiCaps,  F_{3.0}  is numerically above all baselines,
while  F_{0.5}  remains competitive. On MuChin, both boundary scores are
numerically above all baselines, showing that this advantage persists under an
acoustic-domain shift from
  - rev_ev_be4022b6612821c47bd15889 · wrk_b17863388b95b2396a5cf804 · parsed_945d5e4e3f7c492ad071051f [24000, 32000):  MIDI-synthesized training data to accompaniments
separated from real recordings. These results
indicate that explicit intermediate planning improves the organization of
long-range musical structure in end-to-end generation.




The comparison with the matched-data no-layout control further isolates this
structural benefit. Both layout conditions have higher boundary scores than
the no-layout control wherever available, and the generated-layout condition
retains this advantage across all three datasets.
Thus, under the same MIDI-synthesized training data, explicit layout planning
improves boundary agreement in both controlled and automatic generation.




SCM Energy Distance measures agreement between dataset-level structural
complexity distributions rather than song-level layout correctness. On the
two MIDI-derived evaluation sets, our model in the reference-layout condition
records the lowest observed SCM Energy Distance among the non-ablation systems
, indicating that the specified layouts are realized with corpus-level
structural complexity close to the references.
On MuChin,
the SCM Energy
Distance in the generated-layout condition is comparatively high. This weaker agreement is consistent with the
training–evaluation
shift from MIDI-synthesized instrumental music to accompaniments separated
from real vocal recordings, which have substantially different
structural-complexity distributions. However, with training data controlled,
the generated-layout condition has lower SCM than the no-layout condition.
This comparison suggests a structural benefit from layout planning.



 Refer to caption 
Figure 3: Structural effects of layout manipulation for two FreeMIDI and two
MidiCaps examples. Each row presents, from left to right, the target GT under
Prompt A and Layout A, generation under the same prompt and reference layout,
the layout-donor GT under Prompt B and Layout B,
and generation from Prompt A paired with Layout B. For clear visualization,
SSM intensities are normalized independently within each panel. Darker regions
within a panel indicate stronger recurrence. Audio signals in each row are
cropped to their common minimum duration.




Structural Effects of Layout Manipulation



Figure 3 presents four separate
layout-manipulation cases, with two drawn from FreeMIDI and two from MidiCaps.
These cases examine how layout manipulation changes the generated structure
while the text prompt is held fixed. In each
row, item A serves as the target and provides Prompt A and its reference Layout
A. A different item B supplies Layout B, which we refer to as the donor layout.
The SSM for item B is included to visualize the recurrence structure associated
with Layout B. We refer to generation from Prompt A and Layout A as the matched
generation, and generation from the same prompt and Layout B as the manipulated
generation. In these examples, the matched generation
shows recurrence patterns similar to the target reference, while the
manipulated generation loses some target-aligned patterns and exhibits patterns
closer to the donor reference. Because the manipulated generation combines the
target prompt with the donor layout, it can retain structural characteristics
associated with the target while adopting aspects of the donor’s organization.
Together, these cases illustrate that MusicLayout can be manipulated before
audio generation to control the structure of the generated music.






Fine-Grained Regional Controls



We further tested three direct edits to a single 240-second MusicLayout,
holding the text prompt and sampling seeds fixed so that each controlled
condition differed from the original only in the declared MusicLayout fields.
Figure 4 compares the original and
controlled audio over the affected interval.




First, in the 0–11-second introduction, we replaced sparse, high-energy
strings and synthesizer strings with dense, high-energy drums and sparse,
high-energy bass. This edit was expected to add stronger low-frequency rhythmic
content and broadband percussive transients. The controlled spectrogram shows
both effects: energy below 250 Hz becomes dominant and repeated vertical
transients appear across the band.




Second, over 142–196 seconds, we changed every active role to sparse density
and medium energy while leaving the segment boundaries, labels, families, and
instrument identities unchanged. The expected result was a less dense and
less intense realization of the same region. Relative to the original, the
controlled excerpt has visibly reduced broadband activity and its RMS level
decreases by 15% (1.4 dB).




Third, we preserved the complete 0–91-second prefix and rewrote the remaining
form from a largely repeated chorus sequence into a breakdown, bridge, build,
solo, chorus, and outro, together with their associated roles and recurrence
families. The expected result was a new long-range progression after the
preserved prefix. The controlled spectrogram exhibits the intended succession
of contrasting regimes, including the reduced texture of the breakdown and
bridge, the subsequent build, and the denser solo and chorus.
Thus, all three edits produce changes consistent with their specified local or
regional controls.



 Refer to caption 


Figure 4: Paired log-mel spectrograms for three fine-grained MusicLayout
controls: (a) role replacement over 0–11 seconds, (b) reduced density and
energy over 142–196 seconds, and (c) a form rewrite over 91–240 seconds.
Light-blue boxes use matched time–frequency coordinates: A1/A2 mark
low-frequency and broadband changes, B marks reduced broadband activity, and
C1–C3 mark successive stages of the form rewrite. Each pair shares its 0-dB
reference and 80-dB range. Intensities are comparable within a row. Time axes
retain full-song coordinates.




Ablation Study



The three matched-data controls in Table 3 form a
progressive ablation of MusicLayout. First, the finetuned ACE-Step 1.5 control
removes MusicLayout entirely. Second, shuffled-layout training introduces
MusicLayout but pairs each training item with a layout from another item, so
the model learns from mismatched layout–audio pairs. At inference, this model
generates its own layout from the prompt before audio generation, following the
same end-to-end procedure as the full generated-layout condition. Third, shuffled-layout
inference restores correctly paired layouts during training but replaces the
conditioning layout with one from another item at inference.




Shuffled-layout training has favorable values on five of seven metrics relative to the no-layout control for
each of the three datasets. This pattern suggests that
layout-shaped supervision may retain
a generic structural benefit even when item-level information is incorrect.
On the two MIDI-synthesized datasets, our full model with generated layouts
has favorable values on five of seven metrics relative to shuffled-layout training for both
FreeMIDI and MidiCaps. Because both conditions generate layouts at inference,
this pattern suggests that correct layout–audio correspondence during training
provides information beyond the presence of layout-shaped tokens and can
improve long-form music generation when the evaluation domain matches the type
of audio used for training. On MuChin, the two conditions obtain broadly similar
results. This may result from the acoustic-domain shift discussed above, since our
model was trained on MIDI-synthesized audio rather than accompaniments from
real recordings.




Holding correctly paired training fixed, the reference-layout condition has favorable
FAD, KL, SSIM, CLAPScore, and  F_{3.0}  values relative to shuffled-layout inference on both MIDI-derived
datasets. This indicates that item-matched layouts provide a more informative
inference-time conditioning signal than a plausible but unrelated layout.




A shuffled layout remains musically plausible because it comes from a real
piece and retains valid sections, timing, repetitions, and arrang
  - rev_ev_7f51915628105606d28a7c1d · wrk_b17863388b95b2396a5cf804 · parsed_945d5e4e3f7c492ad071051f [32000, 40000): ements.
Shuffling can therefore preserve the corpus-level layout distribution while
breaking item-level correspondence, so low SCM alone does not demonstrate
correct layout control.








4.3 Subjective Evaluation








	
All ( N=59 )	
Exp. ( N=36 )	


System	
F	
M	
T	
F	
M	
T	




GT	
3.200	
3.490	
3.408	
3.000	
3.361	
3.300	


ACE 1.5	
3.283	
3.329	
3.225	
3.031	
3.342	
3.108	


ACE-Step 1.5-FT	
2.931	
2.632	
2.702	
2.631	
2.386	
2.661	


Ours-Ref	
3.064	
3.012	
3.093	
2.989	
2.917	
3.183	


Ours-Gen	
2.914	
2.586	
2.869	
2.733	
2.783	
2.839	






Table 4: Subjective ratings on FreeMIDI and MidiCaps (0–5). F/M/T
denote fidelity, musical impression, and text consistency. Exp. denotes
experienced listeners, and FT denotes matched-data finetuning.





System	
Score	




ACE-Step 1.5	
2.319	


ACE-Step 1.5-FT	
1.444	


Ours (reference layout)	
2.556	


Ours (generated layout)	
2.044	






Table 5: GT-reference structural similarity rated by
music-experienced participants on the same MIDI-derived items (0–5).





To enable a direct comparison with the reference-layout condition, we excluded
MuChin because it does not provide reference layouts. We sampled 10 items each
from FreeMIDI and MidiCaps and assigned them repeatedly to 27 participants,
including 15 with prior music experience. Participants rated audio fidelity,
musical impression, and text consistency on a 0–5 scale, with one decimal
place allowed. Each evaluation compared all five systems,
yielding 59 ratings per system, including 36 ratings from experienced
listeners.




Table 4 shows that comparisons with the matched-data
no-layout control vary with layout condition and listener experience. Across
all participants, the reference-layout condition has higher observed scores on
all three dimensions. Generated-layout scores are broadly comparable,
with similar fidelity and musical impression but higher text consistency.
Within the experienced subset, both layout conditions score numerically higher
than the control across all dimensions. Notably, the reference-layout condition
also has higher observed text consistency than the original ACE-Step 1.5 among
experienced listeners (3.183 vs. 3.108), suggesting that an explicit
MusicLayout can provide an additional control signal for steering music
generation. This pattern may arise because
music-experienced listeners are more attentive to structural organization when
evaluating generated music. ACE-Step 1.5 has the highest observed fidelity
score across the five systems (3.283), above GT (3.200). As discussed above,
this difference is consistent with the acoustic-quality gap between the
MIDI-synthesized data in our experiments and the real recordings used to train
ACE-Step 1.5. It
underscores the need for matched-data controls to
isolate layout planning from training-data differences.




Using the same dataset scope, we conducted a follow-up on a subset of the
previously sampled items. A subset of the experienced participants was shown
the GT reference for each item and asked to rate the structural
similarity of the remaining outputs to the references. The reference-layout
condition received a higher observed structural
similarity than ACE-Step 1.5, providing subjective evidence that MusicLayout
captures reference organization and carries it into generated audio. The
generated-layout condition was slightly weaker because coarse dataset prompts
do not uniquely specify the GT layout. Once predicted, the layout steers
generation toward its own plausible structure. The objective structural
metrics above suggest that these outputs can remain structurally organized even
when they do not reproduce the particular GT structure.








5 Conclusion



We presented MusicLayout, an explicit, time-aligned representation of section
organization, development, and instrument arrangement for a unified
autoregressive audio LM. Generated before audio tokens, it makes structural
planning inspectable and adjustable. The same LM plans the layout and predicts
audio tokens conditioned on it while the synthesis components remain frozen.
Our results suggest that MusicLayout provides an interpretable interface that
supports long-range structural organization and layout-level control.




Despite these benefits, MusicLayout adjusts structural plans only before
synthesis and cannot edit existing audio or regenerate selected regions.
Our reliance on MIDI-synthesized training audio may also limit audio fidelity.
Future work will pursue finer control and higher-quality, structurally aligned
audio data.






Acknowledgments



This work was supported by Ant Group.






Appendix A MusicLayout Representation and Annotation



A.1 Serialization Grammar



MusicLayout is serialized as a discrete text sequence with one optional
piece-level family block and one required segment block. A family records a
piece-local identifier, its member segments, its cardinality, and whether the
members are adjacent. Each segment records an integer-second time span, a
functional section label, a texture, an arrangement-change label, its family
membership and family role, the degree of variation from the family prototype,
a repetition flag, and a list of active instrument tuples. The grammar used in
all reported experiments is summarized below:





<layout>

<families>

<fam> id=fam_K members=sI,sJ count=N adj=true|false </fam>

</families>

<segments>

<seg> id=sI time=A-B label=L texture=T change=C

 fam=fam_K fam_role=R variation=V repeat=true|false

<roles> instrument:register:density:energy | ... </roles>

</seg>

</segments>

</layout>






Family identifiers are local to a piece rather than global semantic labels.
For example, fam_0 denotes one recurring material within the current
piece and may refer to unrelated material in another piece. The extraction
pipeline retains singleton material as an explicitly declared one-member
family with count=1 and adj=true. Its segment uses
variation=unique and repeat=false. For a recurring family,
the first chronological member serves as its variation prototype and is marked
same. Later members are marked same, light_var, or
strong_var according to their distance from that prototype.






A.2 Closed Vocabularies



Table 6 gives the structural vocabularies.
The change field describes the segment’s arrangement-level relation
to its predecessor, whereas fam_role describes its role in the
piece-level recurrence organization. These fields are distinct from the
functional section label.









Field
	


Allowed values
	






Section label
	


intro, verse, prechorus,
chorus, bridge, breakdown, outro,
transition, hook, solo, build
	




Texture
	


layered, rhythm_driven,
melodic_front, harmonic_bed, percussive,
build_up, sparse_pulse, lead_front,
contrast, other
	




Change
	


entry, continuation, lift,
drop, contrast, outro
	




Family role
	


intro_anchor, primary_repeat,
secondary_repeat, adjacent_variant,
outro_anchor, unique
	




Variation
	


unique, same, light_var,
strong_var
	




Register
	


low, mid, high
	




Density
	


sparse, med, dense
	




Energy
	


low, med, high
	



Table 6: Closed structural and arrangement vocabularies in MusicLayout.


The instrument field uses 25 compact categories:
acoustic_piano, electric_piano,
plucked_keyboard, mallet_bell, organ,
accordion_harmonica, acoustic_guitar,
electric_guitar, bass, strings,
orchestral, synth_strings, choir_voice,
brass, sax, woodwind,
synth_lead, synth_pad, synth_fx,
world_plucked, percussion,
reverse_cymbal, sound_fx, drums, and
other. General MIDI program numbers are mapped deterministically to
these categories. Instrument entries retain the segment-local register,
density, and energy attributes. These attributes are defined at the instrument
tuple level rather than duplicated as separate segment-level fields.






A.3 Variation Strength



For each recurring family, we compare every later segment with the first family
member. Let  d_{r}  be the Jaccard distance betw
  - rev_ev_ce82d57b7a6482e56aa245f3 · wrk_c666ddca6b1ddcae6a834df8 · parsed_cebc560162860a90568a1fb3 [0, 8000): 
MIDI-REPA: Improving Text-to-Music Generation with Symbolic Representation Alignment



Song-Ze Yu

  
Fang-Duo Tsai

  
Yi-Hsuan Yang



Abstract

    
State-of-the-art text-to-music models increasingly rely on scaling model capacity, data, and compute, while still learning musical structure directly from dense audio. Yet melody, rhythm, harmony, and structure can be represented compactly in symbolic form. We introduce MIDI-REPA, a representation-alignment framework that derives MIDI supervision from automatic music transcription (AMT) to align intermediate representations of a flow-matching DiT. Building on the 122M-parameter FluxAudio-S baseline from the 2026 ICME Academic Text-To-Music Challenge, we investigate what, where, and when to align. Aligning a MuScriptor-derived piano roll with an early DiT layer throughout the full flow trajectory performs the best. Without additional training data or techniques, MIDI-REPA remains competitive on the ATTM objective metrics while remaining trainable on a single RTX 3090 in about 31 hours. Our results highlight symbolic supervision as a simple and inexpensive learning signal for improving text-to-music generation. We release our transcription pipeline, JamendoMIDI, training code, and audio samples at https://midi-repa.vaclis.net.

  



Index Terms: 
text-to-music generation, symbolic supervision, representation alignment, flow matching, efficient training


††address: 1National Taiwan University 2University of California, San Diego

1 Introduction



Text-to-music generation has made rapid progress in audio quality and musical coherence, that is already difficult for listeners to distinguish from human-made music[24]. Yet such progress largely relies on massive scaling of model capacity, training data, and compute [8, 5, 28], making state-of-the-art developments beyond the reach of most researchers and users.




From autoregressive audio tokens [3] to diffusion [11, 4] and flow-matching objectives [16], models are asked to learn both musical content (melody, rhythm, harmony, structure) and acoustic realization (timbre, production) directly from the audio. However, musicians do not conceive and realize these two aspects of music in the same form. Musical content can be described compactly and structurally by a symbolic score with only a sparse sequence of discrete events, whereas acoustic realization is captured by a dense audio signal with millions of continuous-valued samples. Although audio partly encodes musical content, reconstructing or denoising dense audio representations forces models to learn sparse musical structure alongside far richer acoustic variation, which may underemphasize the former. Conditioning on musical content [25, 23, 22] helps, but musicality degrades without the condition. Large-scale pretraining may mitigate this, but does not show that audio is the best space for learning musical content.




Representation alignment approaches in computer vision have been shown to improve generative models training by guiding intermediate representations toward pretrained encoder features [27]. Recent text-to-music works extend this idea using pretrained audio encoders such as MERT, CLAP, and MuQ [9, 2]. However, these methods primaily align with learned audio representations, and to our knowledge, none directly align with structured musical content. This motivates a more fundamental research question beyond scale alone: Can text-to-music generation be improved by guiding its internal representations toward symbolic musical content?




To answer this question, we introduce MIDI-REPA, a representation-alignment framework that trains a text-to-music flow-matching model from scratch while aligning intermediate representations with symbolic music representations derived from existing automatic music transcription (AMT) systems. Following the 2026 ICME Academic Text-To-Music (ATTM) Challenge setup, we train on its instrumental MTG-Jamendo dataset and build on their provided Diffusion Transformer (DiT)-based FluxAudio-S baseline, without introducing additional training techniques [10]. We systematically investigate what, where, and when to align: which AMT system and aligned representation should serve as the symbolic MIDI teacher, which DiT layer should be aligned, and over which timestep range along the flow trajectory the alignment should be applied.




Our experiments show that symbolic musical content provides an effective learning signal for text-to-music generation. Our best configuration aligns a MuScriptor [19] piano-roll with an early DiT layer (L2) throughout the full flow trajectory. This configuration remains competitive on the ATTM objective metrics, while keeping the backbone at only 122M parameters, using the same training data, and remaining trainable on a single RTX 3090 GPU in approximately 31 hours. As text-to-music models continue to scale, our findings highlight symbolic musical content should not be overlooked as a natural and direct source of supervision during training.




Figure 1: MIDI-REPA framework. Symbolic targets extracted by an AMT system supervise intermediate audio representations through a lightweight projection head and cosine-similarity alignment loss, jointly with the denoising objective. Our design study examines (a) what symbolic target to align, (b) where to apply alignment in the backbone, and (c) when to activate it along the flow-matching trajectory.




2 Method



2.1 MIDI-REPA Framework



As shown in figure 1, for each training audio sample, we precompute a time-aligned symbolic target  \mathbf{s}  offline using a pretrained automatic music transcription (AMT) system [19, 1] as detailed in Section 2.2.2. During flow-matching training, we extract the hidden representation  \mathbf{h}_{\ell,t}  from an intermediate block  \ell  of the
text-conditioned DiT at timestep  t , and use a lightweight
single-layer temporal convolutional projector  g_{\phi}(\cdot)  inspired by iREPA [21] to
project  \mathbf{h}_{\ell,t}  into the symbolic target  \mathbf{s}  space:
 \hat{\mathbf{s}}_{\ell,t}=g_{\phi}(\mathbf{h}_{\ell,t}) .




We retain the original conditional flow-matching objective  \mathcal{L}_{\mathrm{flow}}  and introduce an auxiliary symbolic representation alignment objective  \mathcal{L}_{\mathrm{REPA}} . Let  \mathcal{V}  denote the set of frames with valid symbolic activity. For timesteps within the
alignment interval  \mathcal{T} , the alignment objective is
the negative cosine similarity between the projected hidden
representation and the aligned symbolic target:




	
 \mathcal{L}_{\mathrm{REPA}}=-\frac{1}{|\mathcal{V}|}\sum_{i\in\mathcal{V}}\operatorname{cos}\left(\hat{\mathbf{s}}_{\ell,t}^{(i)},\mathbf{s}^{(i)}\right). 	
	
(1)	





The overall training objective is




	
 \mathcal{L}=\mathcal{L}_{\mathrm{flow}}+\lambda\mathbb{I}[t\in\mathcal{T}]\mathcal{L}_{\mathrm{REPA}}, 	
	
(2)	


where  \lambda  controls the strength of symbolic alignment.
The symbolic target  \mathbf{s} , alignment block  \ell , and
timestep interval  \mathcal{T}  respectively determine
what, where, and when to align.
Both the AMT system and the projector  g_{\phi}(\cdot)  are used only during
training and introduce no additional inference-time computation.
We investigate these three design choices in Sec. 3.






2.2 Experimental setup



2.2.1 Model architecture



We instantiate the framework on FluxAudio-S, the official 122M-parameter baseline from the 2026 ICME Academic Text-to-Music (ATTM) Grand Challenge [10, 6]. The backbone uses T5+CLAP conditioning and contains 12 MMDiT blocks: four joint audio/text blocks followed by eight fused blocks. We index these blocks as L0–L11.
We replace its original audio autoencoder with frozen SAME-L, a semantically regularized music autoencoder [15], to reduce the risk that generation quality is bottlenecked by the audio latent representation. Ten seconds of 44.1-kHz stereo audio are encoded into latents  \mathbf{z}\in\mathb
  - rev_ev_1d69ed39be4be1811e0caf45 · wrk_c666ddca6b1ddcae6a834df8 · parsed_cebc560162860a90568a1fb3 [8000, 16000): b{R}^{T\times C}  with  T=108  frames and  C=256  channels.






2.2.2 Symbolic target extraction



We derive symbolic targets using two AMT systems: the instrument-agnostic
Basic Pitch [1] and the multi-instrument
MuScriptor [19]. Their transcriptions are converted to binary time–pitch representations with  T=108  frames and  P=88  pitches (MIDI 21–108, A0–C8), matching the temporal resolution of the SAME-L latents. Basic Pitch yields a single piano roll, while
MuScriptor yields multi-instrument piano rolls that can be retained as an instrument cube or merged into a single piano roll.




In our preliminary experiments, MuScriptor produces unstable predictions
when conditioned on either no instrument tags or all instrument tags,
motivating the use of instrument conditioning. Since such metadata
are often unavailable in large-scale music datasets, we obtain the
conditioning set using multi-instrument recognition. We benchmark
PANNs, DyMN-L, MATPAC++, and Music Flamingo
 [13, 20, 18, 7]
on MulttiPop [17]. We observe that audio encoders
generally achieve higher recall, whereas the ALM provides higher precision.
Since MuScriptor hard-masks instrument tokens outside the conditioning, we prioritize recall and take the union of MATPAC++ and Music
Flamingo. To reduce confusion among closely related instruments, we map their predictions into  K=7  instrument families: piano, guitar, bass, drums, strings, winds, and synthesizer. This yields a MuScriptor cube  \mathbf{s}\in\{0,1\}^{K\times T\times P} ; merging its instrument channels gives a merged piano roll  \mathbf{s}\in\{0,1\}^{T\times P} . For the cube, each frame’s target is flattened to  KP  dimensions, and the projector output is sized accordingly.






2.2.3 Training data and optimization



We run our transcription pipeline on ATTM’s 55,701 vocal-removed Jamendo tracks [10] and discard 4,624 tracks with unusable outputs, yielding JamendoMIDI, 51,077 audio tracks paired with instrument-stem MIDI. For training, we further exclude 682 Song Describer Dataset (SDD) tracks [14] and 930 ATTM reference tracks from it contains, and reserve 444 tracks for loss monitoring, leaving 49,034 tracks ( \sim 3,161 hours).11
                1
                
                
                
              SDD and ATTM share 13 tracks, all excluded from training. We use SDD for design comparisons and ATTM for the final benchmark. For each training track, we randomly select one of the two challenge caption sources (Qwen and Flamingo) and keep the assignment fixed throughout training. All arms use the same data and initialization seed, AdamW, batch size 128, 300k updates, learning rate  10^{-4}  with 1k warm-up steps and tenfold reductions at 240k and 270k, and  \lambda=0.5 . Noise levels follow  t=\operatorname{sigmoid}(u) ,  u\sim\mathcal{N}(0,1) . Evaluation uses the final EMA ( \sigma_{\rm rel}=0.05 ), 25 Euler steps, and classifier-free guidance 4.5.




Table 1: What to align: Symbolic targets at L4 on SDD. Bold and underline indicate the best and second-best results; gray indicates performance worse than the baseline.



Teacher	
FAD  \downarrow 	
CLAP  \uparrow 	




MuScriptor cube	
 \underline{0.5117\pm 0.0042} 	


 \mathbf{0.2665\pm 0.0030} 


	


MuScriptor roll	


 \mathbf{0.5040\pm 0.0030} 


	
 \underline{0.2603\pm 0.0026} 	


Basic Pitch roll	
 0.5363\pm 0.0036 	
 0.2396\pm 0.0029 	


Baseline	
 0.5275\pm 0.0021 	
 0.2220\pm 0.0021 	





Table 2: Baseline FoG-A over 512 training windows and five noise levels. Bold: top three contributions; these are not alignment-performance ranks.



Layer	
FoG-A	
Rank	
Layer	
FoG-A	
Rank	




L0	
1.1206	
2	
L6	
0.0917	
4	


L1	
0.0869	
5	
L7	
0.0552	
7	


L2	
0.0412	
8	
L8	
0.0365	
10	


L3	
0.0244	
12	
L9	
2.4628	
1	


L4	
0.0779	
6	
L10	
0.0280	
11	


L5	
0.0982	
3	
L11	
0.0389	
9	





Table 3: Where to align: Alignment layer with MuScriptor roll on SDD. L0/L2 are joint blocks; the remaining layers are fused blocks.



Layer	
FAD  \downarrow 	
CLAP  \uparrow 	




L0	
 0.5289\pm 0.0032 	
 0.2431\pm 0.0016 	


L2	


 \mathbf{0.4947\pm 0.0037} 


	


 \mathbf{0.2686\pm 0.0015} 


	


L4	
 0.5040\pm 0.0030 	
 \underline{0.2603\pm 0.0026} 	


L5	
 0.5202\pm 0.0036 	
 0.2588\pm 0.0014 	


L8	
 \underline{0.4980\pm 0.0033} 	
 0.2587\pm 0.0015 	


L9	
 0.5211\pm 0.0045 	
 0.2457\pm 0.0023 	


L11	
 0.5251\pm 0.0036 	
 0.2459\pm 0.0024 	


Baseline	
 0.5275\pm 0.0021 	
 0.2220\pm 0.0021 	





Table 4: ATTM objective comparison on 80 in-domain prompts. Borda ranks are
recomputed over the 17 official systems plus Ours; only the six official
finalists and the FluxAudio-S baseline are shown. Training cost follows ATTM’s peak-FP16-throughput normalization.



System	
Params	


A100-eq GPU-H
	
FAD  \downarrow 	
CLAP  \uparrow 	
CCS  \uparrow 	
Rank	




Submission e07	
402M	
148.9	
 0.417 	
 0.261 	
 0.867 	
 2 	


Submission e01	
189M	
25.1	
 0.577 	
 0.338 	
 0.863 	
 3 	


Submission e05	
499M	
20.0	
 0.487 	
 0.305 	
 0.800 	
 4 	


Submission e08	
450M	
190.3	
 0.495 	
 0.295 	
 0.804 	
 4 	


Submission p05	
2.4B	
60.0	
 0.514 	
 0.306 	
 0.800 	
 6 	


Submission p00	
502M	
48.0	
 0.557 	
 0.311 	
 0.796 	
 7 	


FluxAudio-S	
122M	
25.8	
 0.757 	
 0.088 	
 0.592 	
 18 	


Ours (MuScriptor roll, L2)	
122M	
14.2	
 0.497 	
 0.315 	
 0.829 	
1	











3 MIDI-REPA design study



3.1 Design protocol



Since our setting is instrumental, we exclude SDD captions that mention vocals, leaving 629 prompts from 475 tracks. We select the symbolic target, alignment layer, and timestep interval sequentially, fixing each choice for the later studies. We measure audio quality with Fréchet Audio Distance (FAD) and prompt adherence with CLAP similarity [12, 26]. The baseline uses the training configuration of Sec. 2.2.3 without alignment ( \lambda=0 ). To reduce seed variance, we generate with eight matched seed sets and report the mean with 95% confidence intervals.






3.2 What to align: symbolic target



Following the symoblic target construction in Sec. 2.2.2, we compare Basic Pitch roll, MuScriptor merged roll, and MuScriptor 7-instrument cube at L4 over the full trajectory. Comparing the two rolls tests how the fine-grained transcription accuracy of the AMT system affects representation alignment. Comparing MuScriptor roll and cube tests whether alignment benefits more from instrument-agnostic note content or instrument-stem symbolic structure. We use L4 as the initial alignment point, following prior work favoring early-layer alignment [27].




As shown in Table 1, MuScriptor outperforms Basic Pitch roll on both FAD and CLAP, while Basic Pitch even yields worse FAD than the no-alignment baseline. This suggests that fine-grained transcription accuracy is critical, as noisy symbolic supervision can even degrade generation quality.




Among the roll and cube representations, the merged roll achieves better FAD, whereas the cube obtains higher CLAP score. We hypothesize that the cube preserves richer instrument-stem semantics, but is also more sensitive to noisy stem assignments. Given the above observation that noisy symbolic supervision can degrade generation quality, we use the MuScriptor merged roll in subsequent experiments.






3.3 Where to align: alignment block



Evaluating alignment at every layer is impractical. To narrow down the candidates, we first follow AG-REPA’s Forward-only Gate Ablation (FoG-A) [29], which measures the effect of removing each block on the predicted velocity field. As shown in Table 2, the highest-scoring blocks are L9, L0, and L5. To better capture the trend across depth, we additionally sample representative blocks between and beyond these candidates, yielding the candidate set  \{\mathrm{L0,L2,L4,L5,L8,L9,L11}\} .




As shown in Table 3, alignment improves CLAP at every tested block and improves FAD at all blocks except L0. The first and last blocks perform relatively poorly, while, excluding these endpoints, layers up to L4 general
  - rev_ev_1368c26d3825904a0b0681ff · wrk_c666ddca6b1ddcae6a834df8 · parsed_cebc560162860a90568a1fb3 [16000, 24000): ly outperform the deeper layers, consistent with prior REPA findings that favor early-layer alignment [27], with L8 as an exception in FAD. Interestingly, none of the top FoG-A blocks are good alignment locations in our setting. Although it identifies layers that strongly affect the predicted velocity field, our results suggest that such functional importance does not necessarily translate into suitability for symbolic representation alignment. L2 overall achieves the best FAD and CLAP. We carry the MuScriptor roll aligned at L2 forward to the flow-interval study.






3.4 When to align: timestep interval



We next ask when symbolic alignment is most useful along the
generation trajectory. Does it primarily help establish
musical content before the melody is formed, refine and stabilize the
content after it has emerged, or remain useful throughout generation?




To locate this transition, we inspect the baseline generation trajectory
using the same 25-step Euler sampler described
in Sec. 2.2.3. Generation proceeds normally from  t=1  to a selected
timestep  t . From that state onward, however, we freeze the current guided
velocity and extrapolate directly to the clean endpoint:




	
 \hat{\mathbf{z}}_{0}(t)=\mathbf{z}_{t}-t\,\mathbf{v}_{\mathrm{CFG}}(\mathbf{z}_{t},t,\mathbf{c}). 	
	
(3)	


Decoding  \hat{\mathbf{z}}_{0}(t)  reveals the musical content implied at
timestep  t , not the residual noise in the intermediate state
 \mathbf{z}_{t} .22
              2
              
              
              
            Directly decoding  \mathbf{z}_{t}  indicates when residual noise has diminished enough for the sample to become perceptually music-like.



 Refer to caption 
Figure 2: 
Extrapolated final outputs from different timesteps along the baseline generation trajectory for the prompt “Atmospheric music featuring a soothing vibraphone, enhanced with gentle piano and ambient synth pads, evokes a calm, reflective mood with soft, resonant tones and a spacious, dreamy texture.” Musical structure becomes largely established around  t=0.88 – 0.80 .



As illustrated in Fig. 2, the predicted time–frequency
structure changes substantially at first but becomes largely established
around  t=0.88 – 0.80 . We therefore compare full-range alignment,
alignment before this transition  [0.8,1] , after it  [0,0.8] , and only
during the final refinement stage  [0,0.2] . We additionally test early
boundaries at  0.88  and  0.84  to examine whether
continuing alignment beyond the transition is beneficial.




As shown in Table 5, aligning only before the melody is formed,  [0.8,1] , or only after it has emerged,  [0,0.8] , yields substantially worse FAD than full-range alignment, without improving CLAP. Restricting alignment further to only the final refinement stage,  [0,0.2] , degrades both metrics substantially. Although the narrower early interval  [0.88,1]  achieves the highest CLAP, its FAD is worse than the baseline, indicating a clear fidelity trade-off. Overall, full-range alignment achieves the best FAD while retaining a strong CLAP gain, suggesting that symbolic alignment is most effective when maintained throughout both melody formation and subsequent refinement. We therefore use  t\in[0,1]  in the final configuration.








4 Evaluation



We evaluate the selected configuration on the ATTM’s 80 in-domain prompts using the official objective metrics: FAD, CLAP similarity, and Concept Coverage Score (CCS) [10]. Following the ATTM protocol, FAD is computed with LAION-CLAP music audio embeddings, while CLAP similarity uses audio–text embeddings from its music–speech–AudioSet model. Table 4 compares our model with the six finalists and the organizer’s FluxAudio-S baseline provided by the organizer. Our model remains competitive with substantially larger systems, ranking fourth in FAD, second in CLAP, and third in CCS among the finalists shown. When inserted into the full 18-system objective comparison, the Borda rank recomputed jointly over FAD, CLAP, and CCS places our model at the top.




Table 5: When to align: timestep interval with MuScriptor roll at L2 on SDD. Generation proceeds from  t=1  (noise) to  t=0  (music).



Alignment interval  t 	
FAD  \downarrow 	
CLAP  \uparrow 	




 t\in[0,1] 	


 \mathbf{0.4947\pm 0.0037} 


	
 \underline{0.2686\pm 0.0015} 	


 t\in[0.88,1] 	
 0.5440\pm 0.0042 	


 \mathbf{0.2858\pm 0.0018} 


	


 t\in[0.84,1] 	
 0.5201\pm 0.0038 	
 0.2686\pm 0.0036 	


 t\in[0.80,1] 	
 \underline{0.5200\pm 0.0033} 	
 0.2641\pm 0.0031 	


 t\in[0,0.8] 	
 0.5205\pm 0.0029 	
 0.2683\pm 0.0016 	


 t\in[0,0.2] 	
 0.5828\pm 0.0035 	
 0.2581\pm 0.0024 	


Baseline	
 0.5275\pm 0.0021 	
 0.2220\pm 0.0021 	





Notably, our model uses only 122M parameters and 31.3 RTX 3090 GPU-hours of training (14.2 A100-equivalent GPU-hours based on peak FP16 Tensor throughput used in ATTM comparison), the smallest model and lowest training cost among the finalist shown. Moreover, the official 1,000-track FAD reference set was randomly drawn from the Jamendo training pool and hidden from participants, so systems trained on the full challenge corpus necessarily contain the FAD references in their training data. In contrast, we explicitly exclude all 1,000 reference tracks from training.






5 Limitations and future work



Our study is limited to a low-cost 122M-parameter setting and short-form generation; scaling to larger models and full songs remains future work. Because MIDI-REPA is agnostic to the AMT teacher, it can directly benefit from better transcription systems, which may make richer targets such as the instrument cube more effective. Beyond representation alignment, symbolic information could also serve as an output or an inference-time condition, pointing toward joint audio–MIDI generation and editable, controllable text-to-music models.






6 Conclusion



Modern text-to-music models learn musical structure largely through audio-space objectives alone. We show that symbolic supervision offers a simple, inexpensive, and complementary learning signal. Through a what–where–when design study, we find that aligning a MuScriptor piano roll at an early DiT layer over the full flow trajectory improves both audio quality and text adherence, suggesting that explicit musical structure is a practical training signal for text-to-music generation.








7 Funding Acknowledgement



This work is supported by grants from the National Science and Technology Council of Taiwan (NSTC 114-2628-E-002-013-MY3) and the Ministry of Education (MOE) of Taiwan (for Taiwan Centers of Excellence in Artificial Intelligence).






8 Compliance with Ethical Standards



This study did not involve experiments with human participants; therefore, ethical approval was not required.






References



[1]
R. M. Bittner, J. J. Bosch, D. Rubinstein, G. Meseguer-Brocal, and S. Ewert (2022)

A lightweight instrument-agnostic model for polyphonic note transcription and multipitch estimation.

In Proc. IEEE Int. Conf. Acoust., Speech Signal Process. (ICASSP),

pp. 781–785.

Cited by: §2.1,
§2.2.2.


[2]
Y. Cheng, T. Huang, and C. Tan (2026)

Making the most of limited data: score-aware training for text-to-music generation.

In Proc. IEEE Int. Conf. Multimedia Expo (ICME),

Note: Grand Challenge paper

Cited by: §1.


[3]
J. Copet, F. Kreuk, I. Gat, T. Remez, D. Kant, G. Synnaeve, Y. Adi, and A. Défossez (2023)

Simple and controllable music generation.

In Proc. Adv. Neural Inf. Process. Syst. (NeurIPS),

Vol. 36, pp. 47704–47720.

Cited by: §1.


[4]
Z. Evans, C. Carr, J. Taylor, S. H. Hawley, and J. Pons (2024)

Fast timing-conditioned latent audio diffusion.

In Proc. Int. Conf. Mach. Learn. (ICML),

Vol. 235, pp. 12652–12665.

Cited by: §1.


[5]
Z. Evans, J. D. Parker, M. Rice, C. Carr, Z. Zukowski, J. Taylor, and J. Pons (2026)

Stable audio 3.

arXiv preprint arXiv:2605.17991.

Cited by: §1.


[6]
Z. Fei, M. Fan, C. Yu, and J. Huang (2024)

Flux that plays music
  - rev_ev_58c31c7f4102bed06f26c8b1 · wrk_837d4e339a1e6c496d22a6ce · parsed_214839dc0f86ddab65b87f81 [0, 8000): 
Harmonic Representations in Symbolic Music Transformers are Localized and Controllable


Abstract

    
Transformer models trained on symbolic music have become remarkably capable. However, it is yet unclear how they represent music structure, and whether understanding their internal representations can be used to unlock methods for model control. We examine this through a case study of harmonic analysis: when a music transformer navigates a cadence, what does it internally “know” about its harmonic context, and can that knowledge be used to affect the generation? Using Aria, a LLaMA-based symbolic music transformer evaluated on Bach chorales, we find that harmonic decisions are causally localized progressively from middle layers onward. Linear probes show that mode becomes decodable in the same layer range where patching identifies growing causal effect, while key identity emerges later.
We then confirm these representations are actionable for music generation control:
steering via latent directions corresponding to a specific harmonic change reliably produces a deceptive or minor resolution, while preserving structural coherence and generation quality. This demonstrates that, at inference time, the model’s internal harmonic knowledge can be directly manipulated to control the harmonic output.

  










1 Introduction



Generative models trained on symbolic music have achieved impressive performance in generating coherent and stylistically consistent compositions. Recent systems are capable of producing multi-voice harmonizations [1, 2, 3, 4, 5, 6, 7, 8] and long-range structure [9, 10, 11, 12, 13]. Yet whether their success arises from structured, interpretable representations of musical concepts or from distributed and opaque ones remains unclear. In this work, we focus on harmony as a concrete lens through which to examine these questions: when a music transformer navigates a cadence, what does it internally know about its harmonic context, and where in the network is this information represented?




Understanding internal representations can also benefit model control. In many applications, it is desirable to steer generation toward specific musical properties, enforcing harmonic constraints, modulating between keys, or altering stylistic elements. However, existing control methods often rely on fine-tuning [14, 15] or operate at the input or decoding level [1, 16]. If models possess internal knowledge of harmonic concepts, this knowledge could in principle be identified and directly manipulated at inference time, enabling targeted control without retraining.




Here, we provide evidence that the internal representations of a symbolic music transformer encode harmonic context in a structured and localized form, and that intervening on these representations enables control over harmonic decisions during generation. We study Aria [17], a LLaMA-based symbolic music transformer, evaluated on Bach chorales [18, 19]. To analyze and manipulate its internal computations, we leverage tools from interpretability, including causal interventions that localize where harmonic decisions are computed and targeted manipulations that alter these representations at generation.




Bach chorales provide an ideal testbed for this analysis: they are harmonically rich, governed by well-understood conventions, and admit precise counterfactual construction. By modifying a single note at a cadence, shifting the resolution toward a different harmonic target while keeping the surrounding context fixed, we obtain contrastive pairs that differ in exactly one musically meaningful dimension. This controlled setting enables precise causal analysis of harmonic computation within the model.




Our analysis yields three main findings. First, causal interventions reveal that harmonic decisions emerge progressively from middle layers onward, suggesting that harmonic computation is not present from the start but develops through the network. Second, linear probes trained on the residual stream show that mode (major vs. minor) becomes decodable in middle layers, while key identity emerges later, a dissociation that suggests a processing hierarchy from coarse tonal category to specific tonal center. Third, we demonstrate that these representations are actionable: by amplifying latent directions corresponding to harmonic changes, we can reliably alter the model’s generated resolutions, inducing deceptive (V  \rightarrow  vi) or minor-mode (V  \rightarrow  i) cadences while preserving overall musical coherence. We further show that the geometry of these internal representations reflects known structures of tonal space in music theory. Audio samples, code, and data are available on our webpage11
            1
            
            
          https://adisilber.github.io/harmonic-interp/.




These findings indicate that a symbolic music transformer can encode tonal harmony in a form that is both interpretable and manipulable, suggesting that the internal representations of music generation models can serve as controls for shaping musical structure at inference time.






2 Related Work



Music Generation Models.



Music generation models have made rapid progress, producing high-fidelity audio across genres and styles [20, 21, 22, 23, 24, 25]. On the symbolic side, early neural approaches modeled Bach chorales [1, 2]. Music Transformer [3] laid the ground for transformer-based symbolic generation, inspiring work on tokenization schemes that better capture musical structure [26, 27], controllability via conditioning [28, 29], and new architectures for long-range structure [4]. Recent work has pushed symbolic generation further, scaling to larger models, extending to richer musical contexts, and adding new sources of control [16, 30, 14, 17, 15, 11, 31]. Understanding the inner mechanisms of these models could unlock more intuitive methods of inference-time control for musicians and researchers.






Interpretability in Music Models.



Linear probing [32, 33] has emerged as a tool for understanding internal representations of pretrained models, and has been applied to music models. Castellon et al. [34] show that Jukebox representations transfer to MIR tasks such as genre and key, and self-supervised models such as MERT [35] and MusicFM [36] are likewise evaluated by linear probing of frozen representations. Wei et al. [37] introduce SynTheory and probe Jukebox and MusicGen for core music-theoretic concepts, finding they are encoded in deeper layers, while Koo et al. [38] probe MusicGen attention heads across tasks, including key detection, finding that some musical concepts are localized to a small subset of heads.
Recent work has taken steps toward causal intervention and steering: [39] uses interchange interventions to study how MusicGen composes instrument and genre concepts; [40] adds probe-derived vectors to MusicGen’s residual stream to intervene on chord representations; [41] steers in a feedback loop to control instrument presence; [42] constructs steering vectors from hidden states to control tempo and timbre; [43] applies sparse autoencoders to MusicGen to discover and steer interpretable musical concepts; [44] derives steering directions via Recursive Feature Machines, controlling music theory concepts; [45] steers composer style in symbolic music models; and TADA [46] extends activation patching and steering to audio diffusion models, controlling instruments, genre, and mood.




While prior work has probed for static chord and key attributes [37, 40], none has studied how the model handles dynamic harmonic decisions at structural moments like cadences. Our use of naturalistic contrastive pairs grounded in music theory (minimal edits of real chorales), rather than synthetic stimuli [37], enables precise causal analysis of harmonic decisions.








3 Experimental Setup



Model.



We study Aria [17], a LLaMA-based transformer trained on symbolic music sequenc
  - rev_ev_e35bb54783ffd77f9374f081 · wrk_837d4e339a1e6c496d22a6ce · parsed_214839dc0f86ddab65b87f81 [8000, 16000): es. The model operates autoregressively over tokenized musical inputs and is evaluated without additional fine-tuning.






Dataset and Counterfactual Construction.



We evaluate the model on Bach chorales [18, 19], which provide a structured and harmonically rich testbed. Chorales follow well-defined tonal conventions and contain clear cadential resolutions, making them particularly suitable for controlled analysis of harmonic behavior. We focus on harmonic structure at cadences, short sequences that establish and resolve harmonic tension.
Cadences are extracted using harmonic analysis of music21 [47].
To isolate harmonic decisions, we construct minimal contrastive pairs consisting of an original sequence  x  and a counterfactual variant  x^{\prime} . Given a chorale containing a cadence, we modify a single note at the point of resolution to shift the harmonic outcome (e.g., toward a different tonal resolution), while keeping the surrounding context fixed. This yields pairs of sequences that differ in exactly one musically meaningful dimension.
This controlled setup enables precise causal analysis: by comparing model behavior across original and counterfactual sequences, and by applying interventions between them, we can localize and manipulate the representations responsible for harmonic decisions. In all experiments, we focus on the model’s prediction at the cadence resolution token.








4 Methods



Causal Interventions.



Interchange intervention tests causal relationships between a model’s internal representations and its behavior [48, 49, 50, 51]. Let  f(\cdot)  denote the model, and let  \mathbf{h}_{\ell}(x)  denote the internal representation at layer  \ell  produced during a forward pass on input  x .
Given an original input  x  and a corresponding counterfactual input  x^{\prime} , an interchange intervention replaces  \mathbf{h}_{\ell}(x)  with  \mathbf{h}_{\ell}(x^{\prime})  while keeping the remainder of the computation unchanged, yielding an intervened output:




	
 \hat{y}_{\text{int}}=f\big(x;\,\mathbf{h}_{\ell}\leftarrow\mathbf{h}_{\ell}(x^{\prime})\big), 	
	
(1)	


the operation underlying what is commonly called activation patching [52].
If the intervened output  \hat{y}_{\text{int}}  matches the outcome associated with the counterfactual input, this provides evidence that the intervened representation  \mathbf{h}_{\ell}  plays a causal role in the model’s computation. We quantify this effect using interchange intervention accuracy (IIA) [53]. In our case, since harmony continuations are determined by several generated notes, we use the IIA to score each patched continuation by its first generated note: a success if its pitch class belongs only to the counterfactual resolution chord, a failure if only to the original one, and not counted otherwise. IIA is the fraction of successes among counted samples. See Sec. 5.1 for the counterfactual construction.






Linear Probing.



To assess what harmonic information is represented across layers, we train linear probes [32, 33, 54] on hidden states to predict attributes such as mode and key:




	
 \hat{y}=\arg\max_{c}\;w_{c}^{\top}h^{(\ell)}+b_{c}, 	
	
(2)	


where  h^{(\ell)}  is a model internal representation vector and  c  indexes harmonic attributes. Probe accuracy reflects how well the attribute is linearly decodable from the representation, allowing us to track where harmonic information becomes accessible in the network. We use the trained probe weights to identify linear directions in the representation space that correspond to specific harmonic attributes.






Representation Steering.



To test whether representations are actionable, we perform interventions along a direction
 v\in\mathbf{R}^{d}  in representation space  [55, 56]:




	
 \tilde{h}_{t}^{(\ell)}=h_{t}^{(\ell)}+\alpha v, 	
	
(3)	


where  \alpha  controls the strength of the intervention. We evaluate how this modification affects the generated sequence to test whether  v  corresponds to a meaningful harmonic transformation. Our steering direction represents the subspaces encoding harmonic information.



 Refer to caption 
Figure 1: Local Intervention. A V \rightarrow I cadence is identified in a Bach chorale (left). The chorale is truncated at the end of the V chord, and the chordal third of V is lowered by a semitone, turning V into v (right), yielding an original-counterfactual pair that differs in exactly one note. 






5 Experiments



We evaluate our approach through three complementary analyses: causal interventions to localize harmonic computation, linear probing to characterize how harmonic information is encoded, and activation steering to demonstrate direct control over harmonic output at inference time.




5.1 Where Does the Model Compute Harmonic Representations?



Local Intervention on Bach Chorales.



To study how Aria processes harmonic information, we construct a set of contrastive pairs from Bach chorales [18, 19].
Our goal is to isolate a single harmonic change while keeping all other context identical, enabling precise causal analysis.
We identify cadences with V \rightarrow I resolutions in major chorales and V \rightarrow i in minor chorales using music21 [47]. We then truncate each chorale at the end of the V chord and lower a single pitch (the chordal third of V) by a semitone, turning the major dominant (V) into a minor dominant (v), as shown in Fig. 1; we refer to the edited version as minorized. This manipulation is minimal (single pitch change), yet it redirects the harmonic expectation. We apply this intervention to both major and minor source chorales, yielding  184  and  91  original/counterfactual prompt pairs, each continued with three sampling seeds ( 552  and  273  generation pairs).




Figure 2: Intervention on a single pitch shifts cadence resolution. Modifying a single pitch in a V \rightarrow I or V \rightarrow i cadence substantially redistributes the model’s resolution distribution in both major and minor source chorales.




A Single Pitch Shifts Cadence Resolution.



We first ask whether this minimal intervention is sufficient to affect the model’s harmonic behavior. We feed both the original and the intervened versions to Aria and record how it resolves the cadence. As shown in Fig. 2, the intervention substantially shifts the resolution distribution. In major-source chorales, resolutions to the tonic (I) drop from  87.5\%  to  51.4\% , with mass redistributing toward the submediant (vi) and other chords. In minor-source chorales, the original resolves predominantly to the minor tonic (i;  {\sim}60\% ), while the minorized version substantially reduces this, redistributing mass toward other chords. These results confirm that a single pitch change at a cadence is sufficient to redirect the model’s harmonic output.






Causal Effect of Harmonic Information Emerges in Middle Layers.



We next perform activation patching (interchange intervention) using each original-intervened pair. For each layer separately, we patch the residual stream activation of the last token before generation from the intervened sequence into the original, and measure how much the model’s output shifts toward the intervened resolution. As shown in Fig. 3, early layers (0–5) carry little causal harmonic information, as patching them has minimal effect. An increased causal effect emerges around layer 6, and continues to grow through later layers. This suggests that harmonic computation is not present from the start but develops progressively, with middle layers marking the presence of causally relevant harmonic encoding.








5.2 How is Harmonic Information Encoded?



Figure 3: Causal Effect of Harmonic Information. Patching residual stream representations from minorized into the original sequences at each layer causes an increase in IIA beginning in the middle layers, indicating that harmonic computation develops progressively through the network. Shaded regions denote 9
  - rev_ev_e2707fa4c6992f3ccf4a8e50 · wrk_837d4e339a1e6c496d22a6ce · parsed_214839dc0f86ddab65b87f81 [16000, 24000): 5% confidence intervals.


We investigate whether the harmonic representations from the residual stream are linearly decodable. We test two hypotheses: the model encodes the mode of the chorale (major vs. minor,  2  classes) and the key of the chorale ( 2  modes  \times 12  notes =  24  classes, of which only  18  occur in the corpus). For each, we train a linear probe. We use the original train-test split from [18, 19], and extract activations from the residual stream of the last token of each bar in the training set, yielding  3,176  samples. We train a separate probe for each layer.




Mode is Decodable in Middle Layers.



As shown in Fig. 4, mode classification accuracy rises sharply from chance (50%) in early layers, reaching a peak of 82.1% around layer 8–9, before declining slightly in later layers. This suggests that middle layers are most specialized for encoding tonal category; the model’s representation of whether it is operating in a major or minor context is strongest at this point in the network.






Key Identity Emerges Later.



Key identity (18 classes, chance  =5.6\% ) follows a different trajectory. Probe accuracy remains low through the middle layers, then rises sharply around layer 10, reaching 65.5% by layer 15. This late and steep emergence suggests a processing hierarchy: the model first establishes tonal category (mode) before resolving the specific tonal center (key).




Figure 4: Linear probe accuracy across layers.  Mode (chance = 50%) becomes decodable in the middle layers (from layer 4), while key identity (chance = 5.6%) emerges later in the network (from layer 10). Note that classes might be imbalanced.






5.3 Can Resolution be Directly Controlled through Internal Harmonic Representations?



Having identified that harmonic information is encoded in a decodable form in middle layers, we now ask whether these representations can be manipulated to steer the model’s harmonic output at inference time. In this section, we focus on steering major chorales as a V \rightarrow I major cadence serves as a natural case for harmonic modifications.




Steering Method.



We derive steering directions from the trained probes. Let  w_{c_{1}}  and  w_{c_{2}}  denote the probe weight vectors trained to classify two target classes (e.g. two keys or major vs. minor mode) from the residual stream of layer  \ell . We define the normalized steering vector at a layer  \ell  as:




	
 v_{\ell}=\frac{\overline{\|h_{\ell}\|}\cdot(w_{c_{1}}-w_{c_{2}})}{\|w_{c_{1}}-w_{c_{2}}\|} 	
	
(4)	


where  \overline{\|h_{\ell}\|}  is the mean hidden state norm of layer  \ell  computed once from the corpus, scaling  v_{\ell}  relative to the typical magnitude of the hidden states. We then apply the intervention by adding this vector, scaled by a factor  \alpha , to the residual stream activations. We apply this intervention at all layers  \ell  where probe accuracy is highest, corresponding to the distinct peaks observed in Fig. 4 (layers 11–15 for key steering and 5–10 for mode steering). For each steering condition, we scan a range of  \alpha  values and report the one yielding the strongest harmonic effect. We find that steering all token positions, including generated ones, yields the strongest and most consistent shifts, though all positional settings produce qualitatively similar effects, suggesting that harmonic representations are active globally throughout the sequence rather than concentrated at a single position.






Evaluating Musical Qualities.



We evaluate the quality of steered generations across four dimensions, reported in Table 1. (a) Sequence-level metrics capture structural integrity: structural error rate (malformed <pitch, onset, duration> token triples), degenerate pitch repetition (runs of  \geq 4 identical pitches), and average generated sequence duration. (b) Note-level metrics capture local statistics: out-of-range notes ( \geq 3 notes outside the normal chorales range), average note duration, and pitch variance across the generation. (c) Perceptual Quality is measured using Fréchet Music Distance (FMD) [57] computed against Bach’s original Chorales. (d) Harmony is assessed via two metrics: Roman numeral (RN) entropy, the Shannon entropy of the chord distribution over the first 16 sixteenth-note slots of the generated continuation (higher = more harmonically varied), and top-1 dominance, the fraction of the first bar occupied by the single most common Roman numeral (lower = less degenerate repetition). Together, these metrics allow us to verify that steering shifts harmonic behavior without degrading structural integrity or musical quality.






Mode Steering Produces Diffuse Redistribution.



As shown in Fig. 5, mode steering (optimal with  \alpha=0.25 ) does reduce resolutions to the tonic (I; from 110 to 58 cases), confirming that the mode representation carries some causal influence over harmonic output. However, unlike key steering, the redirected mass does not concentrate on a specific harmonic target, but instead spreads broadly across alternative categories. In addition, while key steering benefits from intervening across all token positions, including generated tokens, mode steering achieves its best results when applied only at the last bar positions, suggesting that mode information plays a limited role in shaping harmonic decisions at generation.




Figure 5: Key and Mode Steering. Applying steering on major chorales with steering directions corresponding to relative and parallel minor keys substantially increases the frequency of alternative resolutions compared to the unsteered baseline, which usually resolves to the major tonic (I). Relative minor steering shifts mass toward the submediant (vi), as it is the tonic of the relative minor, while parallel minor steering produces the most decisive shift toward the parallel minor tonic (i). Mode steering also reduces I resolutions but produces no structured redistribution, without concentrating on a specific harmonic target. Numbers above bars are counts per category. org. & rel. diatonic: the chords diatonic to the original key and its relative minor; par. diatonic: chords of the parallel minor only; other: all remaining resolutions.





Key Steering Shifts Cadence Resolution.



As shown in Fig. 5, key steering substantially redirects the model’s harmonic output. Without steering, resolutions are overwhelmingly to the tonic (I;  81\% ). Applying a relative minor direction (with  \alpha=0.15 ) shifts mass strongly toward the submediant (vi;  32\% ), as it is the tonic of the relative minor. Applying a parallel minor direction ( \alpha=0.1 ) produces a different but equally interpretable outcome, shifting mass toward the parallel minor tonic (i;  57\%  cases). Both interventions produce musically meaningful harmonic changes. As confirmed by Table 1, both interventions preserve generation quality: structural errors remain below 3%, FMD stays relatively close to the unsteered baseline, and RN entropy increases slightly, indicating that steered generations are more harmonically varied rather than collapsing onto a single chord. Together, these results demonstrate that harmonic behavior can be directly controlled at inference time without retraining and without degrading musical quality.







	
Sequence-Level	
Note-Level	
Quality	
Harmony	


	
Struct.	
Pitch	
Avg. gen.	
Out of	
Note dur.	
Pitch	
FMD	
RN	
Top-1	


	
error	
repeat	
duration	
range	
avg	
var.	
	
entropy	
dom.	


	
(%) \downarrow 	
(%) \downarrow 	
(ms)	
(%) \downarrow 	
(ms)	
	
 \downarrow 	
(bits) \uparrow 	
(%) \downarrow 	


Aria (no steering)	
0.0	
0.0	
3740	
0.0	
735	
60	
80.27	
1.26	
59.0	


Relative minor steering	
2.9	
0.0	
3800	
0.0	
728	
55	
85.42	
1.40	
55.3	


Parallel minor steering	
0.0	
0.0	
3783	
0.0	
741	
55	
106.65	
1.50	
49.6	



Table 1: Key Steering Evaluation. Results confirm that generation quality is well-preserved across key steering conditions: structural errors rem
  - rev_ev_5171da5dd04cca6500f8ce08 · wrk_837d4e339a1e6c496d22a6ce · parsed_214839dc0f86ddab65b87f81 [24000, 32000): ain below 3% and out-of-range notes near 0%, FMD stays close to the unsteered baseline (FMD calculated against original Bach chorales; for reference, the FMD between Bach chorales and Bach fugues is 195.97, far larger than any steering-induced change), and RN entropy varies by at most 0.24 bits while top-1 dominance remains near 50% — showing the steered model generates harmonically varied continuations rather than collapsing onto a single chord. For  \downarrow  lower is better, for  \uparrow  higher is better, when no indication similarity to the baseline is preferred.


Figure 6: Relative vs. Parallel probing. Grouping keys by their shared key signature (relative-grouped) yields substantially higher peak accuracy (83.4%) than the baseline 18-class key probe (65.5%) or grouping by parallel keys (65.3%). The probe thus separates key classes more easily when each class is defined by a shared pitch collection (relative grouping) than by a shared root (parallel grouping).

 Refer to caption 
Figure 7: Relative keys are more confusable than parallel keys.
Confusion matrices at probe peak accuracy layer. (a) The full probe shows systematic confusions between relative key pairs (e.g., F major with D minor, Bb major with G minor), indicating that the model might place relative keys close together in representation space. (b) Grouping by shared key signature (relative-grouped) resolves these confusions, yielding a near-diagonal matrix. (c) Grouping by shared tonal center (parallel-grouped) retains more off-diagonal mass, confirming that parallel keys are more distinct.







5.4 Why is Parallel Steering More Effective than Relative Steering?



The steering experiments revealed an asymmetry: parallel minor steering ( \alpha=0.1 ) produced cleaner and more decisive harmonic shifts than relative minor steering ( \alpha=0.15 ), despite requiring a smaller intervention. Surprisingly, parallel minor steering can be achieved by intervening on a single layer (layer 12) while getting equivalent steering effect and generation quality ( 76  out of  118  test cases shift to harmonic resolution toward target key with FMD= 102.05 ), whereas relative minor steering requires the full layer range to produce comparable shifts. This raises a natural question: why does the choice of target key matter, and what does it reveal about how the model internally organizes tonal relationships?




Probing Tonal Relationships.



To investigate how the model organizes tonal space internally, we train two additional linear probes. The relative-grouped probe collapses the 18 keys into 9 classes by shared key signature (e.g., C major and A minor share the same class), while the parallel-grouped probe collapses them into 12 classes by shared tonal center (e.g., C major and C minor). As shown in Fig. 6, the relative-grouped probe achieves higher peak accuracy (83.4%) than both the full probe (65.5%) and the parallel-grouped probe (65.3%). This suggests that grouping the key classes according to key signature made the classes more separable, indicating that the model places relative keys closer together in representation space than parallel keys, making them less distinguishable and harder to steer between.






The Model Confuses Relative but not Parallel Keys.



The confusion matrices shown in Fig. 7 extend this pattern. In the full 18-class probe (Fig. 7(a)), the dominant errors occur between relative pairs (e.g., C major is confused with A minor) while parallel keys are distinguished more cleanly. The relative-grouped confusion matrix (Fig. 7(b)) is nearly perfectly diagonal: once relative pairs are collapsed into the same class, the remaining confusions largely disappear, confirming that relative key internal representation similarity accounts for most of the full probe’s errors. The parallel-grouped matrix (Fig. 7(c)) retains more off-diagonal mass even after collapsing parallel pairs, indicating a different source of similarity.
This explains the steering asymmetry: steering between relative keys means pushing in a direction the model already finds ambiguous, producing less decisive shifts. Steering between parallel keys moves along a direction that is clean and well-separated in the model’s representational space, making a smaller intervention ( \alpha=0.1 ) sufficient to produce dramatic harmonic shifts.






Internal Geometry Mirrors Music Theory.



The internal geometry of Aria aligns with the structure of tonal space in music theory. Relative keys share the same key signature and diatonic pitch collection, differing only in their tonal center. Their musical boundary is inherently ambiguous: composers routinely exploit this ambiguity through pivot chord modulations. Parallel keys share the same tonal center but differ in their pitch collection, key signature, and harmonic vocabulary. The shift between them is unambiguous and immediately perceptible.










6 Conclusion



We investigated how tonal harmony is represented and controlled in Aria, a LLaMA-based symbolic music transformer. Harmonic computation emerges progressively from middle layers onward, where mode becomes decodable before key identity. Steering via latent directions derived from key probes redirects cadence resolution while preserving musical coherence, demonstrating harmonic control at inference time. The geometry of these representations mirrors music theory: relative keys lie closer together than parallel keys in representation space. Our analysis is grounded entirely in Bach chorales, which are more harmonically constrained than broader symbolic music corpora. Whether it holds for less conventional or more chromatic material remains open for future work.








7 Acknowledgement



TRS is supported by ARL, MIT-IBM Watson AI Lab, and Hyundai Motor Company.






8 AI Usage Statement



Large language models were used to assist in polishing portions of this paper’s text, and AI coding agents were used to assist in the development of experimental code. All content, including the scientific claims, experimental results, and references, was created and is the responsibility of the authors.






9 Ethics Statement



This work investigates mechanistic interpretability and controllability of a symbolic music transformer, with the goal of better understanding how such models encode and use musical knowledge. The primary contribution is analytical, we do not release a new generative system or deploy one in a public-facing context.
The ability to manipulate a model’s internal representations to steer its outputs may provide fine-grained generative control that could be valuable for composers, music technologists, and accessibility tools.






References



      
[1]

G. Hadjeres, F. Pachet, and F. Nielsen, “DeepBach: A steerable model for Bach chorales generation,” in Proc. of the 34th Int. Conf. on Machine Learning (ICML), vol. 70, Sydney, Australia, 2017, pp. 1362–1371.



      
[2]

C.-Z. A. Huang, T. Cooijmans, A. Roberts, A. Courville, and D. Eck, “Counterpoint by convolution,” in Proc. of the 18th Int. Society for Music Information Retrieval Conf. (ISMIR), Suzhou, China, 2017, pp. 211–218.



      
[3]

C.-Z. A. Huang, A. Vaswani, J. Uszkoreit, I. Simon, C. Hawthorne, N. Shazeer, A. M. Dai, M. D. Hoffman, M. Dinculescu, and D. Eck, “Music Transformer: Generating music with long-term structure,” in Proc. of the Int. Conf. on Learning Representations (ICLR), New Orleans, LA, USA, 2019.



      
[4]

B. Yu, P. Lu, R. Wang, W. Hu, X. Tan, W. Ye, S. Zhang, T. Qin, and T.-Y. Liu, “Museformer: Transformer with fine- and coarse-grained attention for music generation,” in Advances in Neural Information Processing Systems (NeurIPS), vol. 35, 2022, pp. 1376–1388.



      
[5]

L. Blanchard, C. Holt, and J. A. Paradiso, “AI harmonizer: Expanding vocal expression with a generative neurosymbolic music AI system,” in Proc. of the Int. Conf. on New Interfaces for Musical Expression (NIME), Canberra, Australia, 
  - rev_ev_6a44dbdb6f02a9bffab8542e · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [0, 8000): 
StepAudio 3 Music Technical Report



Chengli Feng, Zhiyue Wu, Jiahao Song, Zheqi Dai, Boyang Wang, Ruibin Yuan, Junming Gong

Affiliation: StepFun ACE The Chinese University of Hong Kong University of California San Diego

  
Wenxiao Zhao, Jing Guo, Gang Yu, Xiangyu Zhang, Xuerui Yang, Chao Yan11footnotemark: 
          1
          
          
          
          
          
          
          
        
††thanks: Corresponding authors: yangxuerui@stepfun.com, yanchao@stepfun.com.


Abstract

    
We introduce StepAudio 3 Music, a large-scale, long-form music generation model that supports explicit musical planning and open-domain text-controlled generation. The StepAudio Music Tokenizer represents audio as a 50-Hz stream from a 65536-entry single codebook, using semantically informed self-supervised and multi-task training to preserve musical structure and reconstruction-relevant information. A flow-matching diffusion Transformer (DiT) predicts continuous StepAudio VAE latents, which our VAE decoder converts into 48-kHz audio. This discrete–continuous design is guided by comparisons of single-codebook VQ, Semantic and Acoustic RVQ, and different DiT configurations. For explicit planning, a Mixture-of-Experts autoregressive model uses ABC notation to produce an intermediate arrangement plan (ABC-CoT) before predicting music tokens, making harmony, rhythm, and melodic structure part of the generation context. A progressive training curriculum and supervised fine-tuning support song and instrumental generation, accompaniment generation from dry vocals, and cover-song synthesis for up to 5 minutes and 30 seconds. With reinforcement learning via direct preference optimization (DPO), the final model achieves the highest AudioBox Content Enjoyment, Content Usefulness, and Production Quality scores and the highest MuQ-MuLan similarity among the evaluated systems, with competitive SongBench results. On the preliminary Artificial Analysis Music Arena Vocals leaderboard, it obtains a Quality Elo of 1105, behind only Suno V5.5 and Mureka and ahead of Suno V5, MiniMax models, and other systems. Audio demonstrations are available at https://stepaudiollm.github.io/step-audio-3-music.

  



    
 [Uncaptioned image]  [Uncaptioned image]   


  


 Refer to caption 
Figure 1: Relative performance across MuQ-MuLan, AudioBox-Aesthetics, and SongBench.
Outer arcs identify the three benchmark families. Scores are divided by
the best observed score per metric (1.0), not a theoretical maximum;
the radial axis is truncated to 0.60–1.00.
Purple denotes StepAudio 3 Music. Compare systems within each metric;
polygon area is not an aggregate score. Curves provide a visual approximation;
exact scores are in table 3.




1 Introduction



Recent years have seen substantial progress in the audio quality, duration, and task coverage of music generation models. Diffusion and flow-matching methods model complex acoustic distributions in continuous audio latent spaces, while diffusion Transformers (DiTs) provide an architecture for modeling long temporal contexts. Stable Audio’s long-form latent diffusion model extended this approach to music with coherent full-length structure; DiffRhythm explored joint generation of vocals and accompaniment for complete songs; and ACE-Step further improved the efficiency of diffusion-based music synthesis [1, 2, 3]. These advances have established a strong acoustic foundation for automatic music creation, bringing increasing attention to the organization of melody, arrangement, and long-range structure.




As generation moves from excerpts to complete songs, models must coordinate decisions at different scales: long-range musical choices about melodic development, section transitions, and the relationship between lyrics and music, alongside detailed acoustic realization of timbre, vocal texture, and transients. Hierarchical architectures combining language models with diffusion or flow-matching renderers provide an important route to this coordination. Seed-Music integrates autoregressive modeling and diffusion within a unified framework for conditioned song generation and editing [4]. InspireMusic uses an autoregressive Transformer to predict single-codebook audio tokens, followed by a flow-matching model that supplies high-sampling-rate acoustic detail [5]. Qwen-Music and ACE-Step 1.5 further explore the collaboration between language models and DiTs, assigning music sequence organization and high-fidelity rendering to different components [6, 7]. A recent full-song framework combines an eight-codebook RVQ tokenizer with hierarchical autoregressive token modeling and FullDiT, a flow-matching renderer operating in continuous VAE latent space [8]. This division of labor supports long-form generation and creates an opportunity to introduce musical planning before acoustic synthesis.




Music chain-of-thought (CoT) approaches make part of this planning explicit. MusiCoT, introduced by Kunlun, constructs an intermediate sequence of musical thoughts from quantized CLAP representations before generating audio tokens, allowing analysis of properties such as instrumental arrangement [9]. Qwen-Music introduces Melody-CoT, which uses melody tokens to plan vocal melodic contours before full-song generation and provides melody conditioning for cover synthesis [6]. ACE-Step 1.5 uses a language model to generate musical metadata, lyrics, and captions that guide subsequent synthesis [7]. Together, these approaches illustrate an expanding role for intermediate representations: beyond connecting model components, they can explicitly guide musical content and structure.




For controllable music creation, such a plan should also be understandable and actionable for the creator. Global text prompts describe genre, mood, and instrumentation, whereas specific creative decisions often concern how a phrase develops, where a chord changes, or how a chorus melody relates to a verse. Prior work has explored these musical elements as direct control conditions. JASCO combines global text descriptions with local conditions such as chords, melodies, and drum tracks to provide temporally grounded control [10]; Seed-Music supports score conditioning and subsequent editing of lyrics and vocal melodies [4]. InstructME supports instruction-guided music editing and remixing with latent diffusion, using multi-scale source features and chord conditioning to promote consistency and harmony [11]. These capabilities motivate a further question: how can a model’s own intermediate plan expose clear musical semantics and temporal structure, so that creators can inspect and revise its arrangement decisions before audio is generated?




Symbolic music offers a natural language for this interface. ChatMusician uses text-compatible ABC notation for music understanding and generation, demonstrating that language models can directly work with scores and musical conditions such as chords, melodies, and form [12]. SongComposer jointly models lyrics and melodies through explicit representations of lyrics, pitch, duration, and rests [13]. These studies establish a basis for expressing musical content as structured sequences that language models can process and creators can read. Such representations can complement open-domain text conditioning with an explicit planning interface, provided that the generation model can connect musical structure to its acoustic realization.




We introduce StepAudio 3 Music, a large-scale, long-form music generation model that supports explicit musical planning and open-domain text-controlled generation. The system combines a generation-oriented music tokenizer, a Mixture-of-Experts (MoE) autoregressive model, and a flow-matching DiT renderer. Lyrics, text prompts, and task-specific references provide creative conditions, while explicit planning supplies a structured musical context when enabled. As illustrated in figure 2, these components separate music r
  - rev_ev_fed515de1560bc7312ba0065 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [8000, 16000): epresentation, sequence modeling, and acoustic realization.




A reliable audio representation is fundamental to long-form generation. We conduct a controlled comparison of single-codebook vector quantization (VQ), Semantic residual vector quantization (RVQ), and Acoustic RVQ at a common rate of 25 Hz. Multi-codebook RVQ provides stronger acoustic reconstruction, whereas single-codebook VQ offers a more predictable autoregressive target and supports more stable musical development. This finding highlights a generation-oriented trade-off: a representation must preserve acoustic information while enabling the language model to maintain musical consistency over long sequences. The representation that reconstructs best is therefore not necessarily the one best suited to autoregressive generation.




Based on this finding, the StepAudio 3 Music Tokenizer adopts a 50-Hz single-codebook representation with 65536 entries, providing denser temporal supervision while retaining a single token stream. We train the tokenizer with semantically informed self-supervised and multi-task objectives to preserve both musical information and reconstruction-relevant detail. A flow-matching DiT then predicts continuous StepAudio VAE latents, which our VAE decoder converts into 48-kHz waveform audio. This division of labor lets the autoregressive model focus on musical sequence organization while the continuous renderer supplies acoustic detail.




For explicit musical planning, we use ABC notation to express an intermediate arrangement plan, referred to as ABC-CoT. In this mode, the MoE model first organizes chords, tempo, meter, key, bar structure, and melody into a readable plan, then predicts music tokens conditioned on it. ABC-CoT complements global text instructions with a temporally structured context and exposes arrangement decisions for inspection and revision before synthesis. Training on music-to-ABC and ABC-to-music tasks connects this symbolic representation to audio. The goal is to translate musical plans into coherent performances; adherence to individual notes, chords, and bars is distinct from the caption alignment measured in our current evaluation.




The model follows a progressive, multi-task training curriculum. Large-scale pre-training establishes general music generation, recognition, and understanding capabilities; multi-task mid-training introduces explicit planning and task-specific reference conditioning; and high-quality annealing focuses the training distribution on core creation tasks. Supervised fine-tuning strengthens task execution, and Direct Preference Optimization (DPO) aligns outputs with expert judgments of condition adherence and musical quality. The resulting system supports song generation, instrumental generation, accompaniment generation from dry vocals, and cover-song synthesis for durations of up to 5 minutes and 30 seconds, with text, notation, and reference conditions supporting complementary forms of creative control.




Our main contributions are as follows:


• 

A generation-oriented music representation and renderer. Controlled 25-Hz comparisons of single-codebook VQ and Semantic and Acoustic RVQ motivate a 50-Hz, 65536-entry single-codebook StepAudio Music Tokenizer. Semantically informed training preserves musical structure and acoustic information, while a flow-matching DiT and our StepAudio VAE provide 48-kHz rendering.




• 

Text-controlled generation with explicit musical planning. A MoE autoregressive model supports open-domain text conditions and task-specific references. For planning, ABC-CoT expresses harmony, rhythm, melody, and form as a readable intermediate arrangement before music-token prediction. Music-to-ABC and ABC-to-music training connect the symbolic plan to its acoustic realization.










2 Model Architecture



2.1 System Overview



StepAudio 3 Music supports open-domain text-controlled generation and explicit musical planning through a shared autoregressive backbone. As shown in figure 2, a Mixture-of-Experts decoder conditions on lyrics, a text prompt, and optional task-specific references to predict music tokens. The StepAudio Music Codec provides the interface between this discrete sequence and high-fidelity audio, separating long-range musical organization from acoustic rendering.




The StepAudio Music Tokenizer represents audio with one discrete token per frame at 50 Hz from a 65536-entry single codebook. A flow-matching DiT detokenizer maps the token sequence to continuous StepAudio VAE latents, after which our frozen VAE decoder reconstructs 48-kHz waveform audio. The codec is trained independently and held fixed while the autoregressive music model is optimized, allowing the two stages to specialize in sequence prediction and acoustic realization, respectively.




When explicit planning is enabled, the autoregressive model first produces an ABC-CoT arrangement plan and incorporates it into the context for music-token generation. This mode complements text conditioning with a temporally structured musical representation, as detailed in section 2.2.



 Refer to caption 
Figure 2: Overview of StepAudio 3 Music.
Lyrics, a text prompt, and optional task-specific references are serialized for a trainable Mixture-of-Experts autoregressive model. In ABC-CoT mode, the model first produces an explicit arrangement plan and then predicts a 50-Hz sequence from a 65536-entry single codebook. A separately trained renderer generates 50-Hz StepAudio VAE latents with a flow-matching DiT and decodes them into 48-kHz waveform audio. The renderer is held fixed during autoregressive-model training.




2.2 Explicit Musical Planning with ABC Notation



For explicit musical planning, the LLM uses ABC notation to represent an intermediate arrangement. The ABC-CoT plan combines global attributes, including tempo, meter, and key, with chords, bar structure, and a melodic sequence. These fields specify musical content at distinct temporal scales: global attributes establish the musical setting, while the chord and note sequence describes how it develops over successive bars.




Let  c  denote the lyrics, text prompt, and optional reference conditions,  a  the ABC-CoT plan, and  m_{1:T}  the sequence of music tokens. The MoE model uses the following two-pass factorization:




	
 p_{\theta}(a,m_{1:T}\mid c)=p_{\theta}(a\mid c)\prod_{t=1}^{T}p_{\theta}(m_{t}\mid c,a,m_{<t}). 	
	
(1)	


In the first pass, the model produces the arrangement plan. The completed plan is appended to the context, and the second pass predicts the 50-Hz music-token sequence. Both passes use the same autoregressive backbone. The renderer then realizes the predicted sequence acoustically.




This factorization makes ABC notation a conditioning interface for melody, harmony, rhythm, and form. In text-and-lyrics generation, the model produces the symbolic plan from the requested conditions; in ABC-to-music generation, the ABC sequence itself supplies the musical condition. Training on both music-to-ABC and ABC-to-music tasks connects symbolic descriptions with their acoustic realizations, as detailed in section 4.2. ABC-CoT therefore places explicit musical decisions in the generation context before acoustic synthesis. The degree to which the generated audio follows those decisions remains an empirical question, distinguished from caption alignment in section 5.






2.3 Music Codec



Our codec study follows a bottleneck-first diagnosis guided by end-to-end generation quality rather than reconstruction fidelity alone. We first hold the discrete representation fixed and ask whether a stronger continuous renderer—through a higher-capacity VAE latent space or a larger DiT—raises final quality. The detokenizer analysis below separates direct VAE reconstruction from token-conditioned rendering and complements the reported objective metrics with internal perceptual comparisons. Across these analyses, gains from a stronger VAE repre
  - rev_ev_48067ec25c2652632175be78 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [16000, 24000): sentation or a larger DiT do not translate consistently to the complete token-conditioned pathway. This behavior identifies the discrete representation as an effective ceiling under the tested renderer configurations and motivates the tokenizer and bottleneck study that follows.




The StepAudio Music Codec provides the interface between continuous audio and the autoregressive model. Its discrete representation must satisfy two competing requirements. First, it must preserve sufficient information for the detokenizer to synthesize high-fidelity music. Second, it must form a stable and predictable sequence from which the language model can learn melody, rhythm, harmony, and vocal content. A codec optimized exclusively for reconstruction may devote much of its capacity to timbre, transients, and local spectral variation. Semantically similar passages can have many acoustically valid realizations, so preserving every local detail can increase the conditional uncertainty of token prediction. Conversely, an excessively compressed semantic representation can simplify language modeling while limiting the quality of acoustic reconstruction. Our codec is designed to balance these objectives.




The codec comprises a music tokenizer and a DiT-based detokenizer. The tokenizer converts 24-kHz audio into a 50-Hz stream of discrete tokens. Conditioned on these tokens, the detokenizer generates continuous VAE latents, which are decoded into 48-kHz waveform audio. We analyze this chain from downstream to upstream: first the VAE latent representation and DiT capacity, then the discrete bottleneck and the selected tokenizer architecture. Their training procedures are collected in section 4.1.






2.4 Flow-Matching Music Detokenizer



The StepAudio Music Detokenizer generates continuous VAE latents instead of predicting waveform samples directly. Conditioned on the 50-Hz music tokens, a DiT produces the 50-Hz, 64-channel latent representation of our StepAudio VAE; the frozen StepAudio VAE decoder then converts the generated latents into 48-kHz waveform audio. The token sequence and VAE latents share the same frame rate and are aligned frame by frame before the discrete condition is concatenated with the DiT input.




Long-form generation is performed in 30-second chunks. The first chunk begins with an all-zero two-second VAE-latent context; each subsequent chunk is conditioned on the final two seconds of the latent sequence generated for the preceding chunk. This recurrent context transfers local acoustic state across chunk boundaries and supports continuous long-form rendering. The corresponding training examples and conditioning procedure are described in section 4.1.2.




For each target segment, the token sequence is the only conditioning signal that spans its complete duration; the two-second VAE-latent context carries only local continuity from the preceding audio. Content absent from both the token stream and this short context therefore cannot be recovered reliably by increasing renderer capacity alone. A stronger conditional generator can learn a more expressive token-to-latent mapping and can improve the plausibility of synthesized details, but it cannot reconstruct source-specific information that its conditioning does not preserve. We hold the tokenizer fixed, use its ground-truth tokens to avoid confounding the analysis with autoregressive prediction errors, and study two possible downstream bottlenecks: the VAE latent representation and the capacity of the DiT. The quantitative results are collected in the detokenizer ablation in section 5.4.1 (table 4).




The native 50-Hz StepAudio VAE achieves better direct encode–decode reconstruction than the 25-Hz StepAudio VAE. We therefore use the 50-Hz latent representation for the token-conditioned renderer. At this fixed rate, scaling the DiT from 0.9B to 4B or 8B parameters does not produce a consistent gain: the 0.9B model gives the best MCD, MS-Mel-L1, MS-STFT-L1, SI-SNR, and UTMOS, while the 4B model gives the best SDR. These results indicate an effective information ceiling imposed by the tokenizer under the tested renderer configurations. We adopt the 0.9B DiT and shift the design focus upstream to the tokenizer.






2.5 Discrete Bottleneck Design



Motivated by the effective ceiling observed in the detokenizer study, we compare the three candidate bottlenecks summarized in figure 3: single-codebook VQ, Semantic RVQ, and Acoustic RVQ. To isolate the effect of bottleneck structure, all three candidates operate at a common 25-Hz frame rate. They use the same bidirectional Conformer backbone and multi-task supervision described in section 4.1.1, keeping sequence length and training conditions comparable across variants. Each candidate tokenizer is frozen and paired with an independently trained DiT detokenizer. Reconstruction from ground-truth tokens measures the recoverable information in the discrete representation, while FastLM token-prediction accuracy and reconstruction from predicted tokens measure language-model predictability and end-to-end generation quality.



 Refer to caption 
Figure 3: Discrete bottleneck designs considered for the music tokenizer.
The controlled comparison uses a common 25-Hz frame rate for all three variants.
(a) Single-codebook VQ produces one semantic token  q_{1}  per frame.
(b) Semantic RVQ quantizes residuals within the same semantically supervised latent space; the aggregate embedding  \sum_{i}e_{i}(q_{i})  is processed by the upper encoder under the shared multi-task objectives.
(c) Acoustic RVQ freezes the semantic tokenizer and quantizes the residual between an acoustic feature and the aligned semantic feature.
Teal elements denote semantic representations and tokens, green denotes acoustic features, and blue denotes acoustic residual tokens. A separate DiT detokenizer is trained for the final comparison after each tokenizer is frozen and is omitted from the diagram.


Single-codebook VQ.



Single-codebook VQ produces one token  q_{1}  for every 25-Hz frame in the controlled comparison. Its embedding  e_{1}(q_{1})  is passed through the upper Conformer layers and optimized by the CTC, Mel, and Chroma objectives. Because the language model predicts only one token stream, this representation has the simplest prediction target and the shortest error-propagation path.






Semantic RVQ.



Semantic RVQ replaces the single VQ module at the same bottleneck. It sequentially quantizes the residual representation into  N  token streams,  q_{1},\ldots,q_{N} , and aggregates their codebook-specific embeddings as




	
 \mathbf{z}_{\mathrm{RVQ}}=\sum_{i=1}^{N}e_{i}(q_{i}). 	
	
(2)	


The aggregate is processed by the upper Conformer layers and trained with the same CTC, Mel, and Chroma objectives. Consequently, all codebooks are jointly optimized within the shared, semantically supervised representation space rather than being dedicated exclusively to low-level acoustic residuals.






Acoustic RVQ.



Acoustic RVQ adapts the dual-stream principle introduced for speech coding in DualCodec [14]. We first train and freeze a single-codebook semantic tokenizer that produces  q_{1}  and its embedding  e_{1}(q_{1}) . A separate acoustic encoder extracts a continuous acoustic feature from the waveform. Additional RVQ codebooks encode the residual between this feature and the aligned semantic representation into  q_{2},\ldots,q_{N} . During decoding, the residual embeddings  \sum_{i=2}^{N}e_{i}(q_{i})  are added to the semantic embedding and passed to the codec decoder. The acoustic residual streams are optimized primarily for waveform reconstruction and are not directly constrained by the semantic objectives.




Multi-layer RVQ is commonly used to increase the capacity of high-fidelity music codecs. MiniMax Music 3, for example, uses eight codebooks: a first codebook with 16,384 entries for core musical structure, followed by seven 1,024-entry residual codebooks for pr
  - rev_ev_0b0ce8b72c9dba4306b30389 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [24000, 32000): ogressively finer acoustic detail [15]. This design illustrates the representational capacity of RVQ, but the number and size of its codebooks do not by themselves determine whether the tokens are easy for an autoregressive model to predict. The placement of semantic supervision relative to residual quantization is equally important.




At the common 25-Hz rate, both Semantic RVQ and Acoustic RVQ provide substantially better reconstruction fidelity than single-codebook VQ when decoded from ground-truth tokens. This advantage does not necessarily carry over to generation from predicted tokens. Acoustic RVQ is difficult for FastLM to predict: unlike the features used by Semantic RVQ, its acoustic residual features do not undergo pre-clustering. In subjective listening evaluations by our internal music experts, generations based on Acoustic RVQ are judged poor in both audio fidelity and musicality.




FastLM predicts Semantic RVQ more reliably, producing generated audio with good fidelity. However, the same internal music experts find that its musicality remains weak. We attribute this degradation to error accumulation across residual codebook streams: prediction errors are combined when embeddings are aggregated, and errors in earlier codebooks can affect subsequent predictions. In contrast, single-codebook VQ incurs only a modest reduction in generated audio fidelity relative to Semantic RVQ while maintaining good musicality, as assessed by the same experts. These comparisons motivate selecting single-codebook VQ for generation rather than choosing a bottleneck solely for its reconstruction quality.




After selecting the single-codebook design, we conduct a separate 25-Hz versus 50-Hz ablation using the same dataset. We observe no noticeable difference in the audio fidelity of the generated music, but the 50-Hz configuration improves musicality. We hypothesize that this benefit arises from the denser token-level supervision: for the same amount of music, a 50-Hz representation provides twice as many training tokens as a 25-Hz representation. It therefore increases the number of prediction targets available from the existing corpus, rather than adding new musical material. Given the scarcity of music training data, we adopt 50 Hz with a 65536-entry single codebook as the final model setting. Although this choice doubles the autoregressive sequence length, it retains the single-stream prediction structure favored by the 25-Hz bottleneck comparison. The resulting tokenizer architecture is described below, and its training objectives are detailed in section 4.1.1.








2.6 StepAudio Music Tokenizer



The StepAudio Music Tokenizer uses a Mel frontend followed by a 24-layer bidirectional Conformer [16]. The frontend converts 24-kHz audio into a 100-Hz Mel representation and subsamples it to 50 Hz. The model contains approximately 0.6 billion parameters, with a hidden dimension of 1,024. A single-codebook VQ bottleneck sits between the lower and upper 12-layer Conformer stacks. The lower stack projects its output into a 32-dimensional space for quantization with 65536 entries; the quantized embeddings are projected back to the hidden dimension before the upper stack. The three-stage optimization of this architecture is described in section 4.1.1.




The resulting tokenizer emits one token per frame at 50 Hz. Because the codebook contains  65536=2^{16}  entries, each token can be represented by 16 bits. The corresponding nominal bitrate is therefore




	
 50~\mathrm{frames/s}\times 16~\mathrm{bits/frame}=800~\mathrm{bit/s}, 	
	
(3)	


excluding entropy coding and auxiliary side information.








3 Data Pipeline



Large-scale music training data must satisfy both acoustic and structural quality requirements. Music samples vary in bandwidth, content type, language, transcription quality, and structural metadata. We therefore construct an automated pipeline that progressively filters low-quality material and converts each retained song into a structured training record. As illustrated in figure 4, the pipeline performs frequency-band analysis, audio-event detection, source separation, language identification, multilingual lyrics transcription, and song-structure analysis.



 Refer to caption 
Figure 4: Music data cleaning and structured annotation pipeline.
Raw audio is filtered for bandwidth and content quality, separated into vocal and accompaniment stems, routed to language-appropriate transcription systems, and aligned with predicted song sections to produce structured training records. Dashed branches indicate rejection or auxiliary data paths.


3.1 Acoustic Quality and Content Filtering



We first analyze the spectrum of each audio file to estimate its effective bandwidth. This model-free stage identifies low-bandwidth recordings and likely artificial upsampling. The resulting bandwidth measurements provide a basic indicator of technical audio quality and are used to remove samples with severely degraded or insufficient spectral information.




We then perform multi-label AED using the audio event detection module of FireRedVAD, provided as part of FireRedASR2S [17]. The module detects speech, singing, and music, producing event timestamps and posterior probabilities. These predictions support content filtering to exclude non-musical recordings and samples with insufficient musical content before source separation and lyrics transcription. This early filtering step reduces downstream computation and limits the propagation of irrelevant material through the annotation pipeline.






3.2 Source Separation and Multilingual Lyrics Transcription



For each retained sample, we use Demucs [18] to separate the original mixture into vocal and accompaniment tracks. The isolated vocal track is used for language identification and lyrics transcription, while the original mixture and accompaniment are retained for structural and music-related analysis. Performing recognition on separated vocals reduces interference from instrumentation and improves the reliability of both language and lyrics predictions.




We identify the primary vocal language using MMS-LID [19]. Samples with sufficiently reliable language predictions are routed to a language-appropriate automatic speech recognition system; samples with uncertain predictions are excluded from downstream lyrics annotation. Chinese- and English-language songs are transcribed with FireRed ASR [20], while other supported languages are processed with WhisperX [21]. This routing strategy exploits the complementary strengths of the two recognition systems and improves the robustness of multilingual transcription.




For every recognized segment, we retain the transcribed text, start and end timestamps, and ASR confidence. Segment timestamps later align lyrics with predicted song sections, while confidence scores provide a quality signal for filtering and task-specific data selection. Depending on the downstream objective, samples with low confidence or poor lyrics–audio alignment are either removed or assigned explicit quality labels. This policy limits annotation noise while preserving corpus scale and musical diversity.






3.3 Song Structure and Training Records



After obtaining timestamped lyrics, we apply SongFormer [22] to analyze the global structure of each complete song. The model partitions the audio into sections such as introductions, verses, choruses, bridges, and outros. Each lyrics segment is assigned to the corresponding section according to its temporal overlap with the predicted boundaries.




The final record contains the detected language, timestamped lyrics, section labels and boundaries, frequency-band measurements, and ASR confidence scores. These structured annotations support subsequent filtering and provide supervision for lyrics-to-song generation, song-to-lyrics recognition, and long-form song-structure modeling. By retaining both annotations and their associated conf
  - rev_ev_93531a512c12af3b517aa1c9 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [32000, 40000): idence signals, the pipeline enables different training stages to apply task-specific quality thresholds without discarding the underlying corpus prematurely.








4 Training



Training proceeds from the audio representation to the language model. We first train the StepAudio Music Tokenizer and the DiT renderer, then hold the codec fixed while optimizing the MoE language model. LLM pretraining develops text-conditioned generation and explicit musical planning through a progressive multi-task curriculum connecting text, ABC notation, and music tokens. Post-training specializes the model for music creation and aligns its outputs with expert listening preferences.




4.1 Tokenizer & DiT Training



The audio codec is trained independently of the LLM. The tokenizer learns a discrete representation through three successive stages, after which its parameters are frozen for token-conditioned DiT training. The final codec uses a 50-Hz, 65536-entry single-codebook representation; the 25-Hz variants in section 2.5 serve only as controlled comparisons of bottleneck structure.




4.1.1 Tokenizer Training



We progressively introduce musical supervision and discretization into the Conformer architecture described in section 2.6. Figure 5 summarizes the three stages and the checkpoint initialization between them.




Stage 1: Self-Supervised Pretraining.



We adapt the BEST-RQ self-supervised objective [23] for music pretraining. In our implementation, the input waveform is processed through an online branch and a clean target branch. In the online branch, randomly selected contiguous waveform spans are replaced with Gaussian noise before Mel extraction. The corresponding Mel regions therefore contain broadband stochastic energy rather than zeroed or directly masked Mel bins. These corrupted features are passed through the frontend and the 24-layer bidirectional Conformer. In the target branch, clean Mel features from the uncorrupted waveform are processed by a frozen random-projection quantizer to produce discrete targets. The model predicts the clean targets, and the BEST-RQ objective is evaluated only at 50-Hz positions aligned with the waveform-domain corruption mask.






Stage 2: Multi-Task Representation Learning.



Inspired by the progressive separation of representation learning and discretization in Duo-Tok [24], Stage 2 is initialized from Stage 1 and introduces multi-task supervision over full-song inputs. A CTC head uses normalized lyrics to provide linguistic and vocal-content supervision. A Mel reconstruction objective encourages the representation to retain timbre, energy, transients, and local spectral structure, while a Chroma reconstruction objective promotes the preservation of pitch class, tonality, and harmonic organization. Together, these objectives adapt the self-supervised representation into a structured space suitable for music tokenization.



 Refer to caption 
Figure 5: Three-stage training pipeline for the StepAudio Music Tokenizer.
Stage 1 adapts BEST-RQ pretraining with bidirectional Conformer blocks. Contiguous waveform spans are replaced with Gaussian noise before Mel extraction, and the BEST-RQ loss is evaluated only at the corresponding positions in the aligned 50-Hz sequence. Stage 2 introduces full-song CTC, Mel, and Chroma supervision. Stage 3 inserts a single-codebook VQ bottleneck with 65536 entries between the lower and upper 12-layer Conformer stacks, producing one discrete music token per frame at 50 Hz. Each stage is initialized from the checkpoint produced by the preceding stage.




Stage 3: Discrete Tokenization.



Stage 3 is initialized from Stage 2 and inserts a discrete bottleneck between the 12th and 13th Conformer blocks. The lower 12 layers encode the audio into a continuous music representation, which is projected into a 32-dimensional space and quantized using a single codebook with 65536 entries. The quantized embeddings are projected back to the Conformer hidden dimension, processed by the upper 12 layers, and trained with the same CTC, Mel, and Chroma heads. Abstractly, the joint training objective is




	
 \mathcal{L}_{\mathrm{tokenizer}}=\lambda_{\mathrm{CTC}}\mathcal{L}_{\mathrm{CTC}}+\lambda_{\mathrm{Mel}}\mathcal{L}_{\mathrm{Mel}}+\lambda_{\mathrm{Chroma}}\mathcal{L}_{\mathrm{Chroma}}+\lambda_{\mathrm{VQ}}\mathcal{L}_{\mathrm{VQ}}, 	
	
(4)	


where the four terms denote lyric recognition, Mel reconstruction, Chroma reconstruction, and vector-quantization objectives, respectively. This combination encourages each token to retain both musically structured content and reconstruction-relevant acoustic information.








4.1.2 DiT Training



Once the tokenizer is trained, we freeze it and train the flow-matching DiT on its ground-truth music tokens and the corresponding continuous latents from the StepAudio VAE. The discrete condition is aligned frame by frame with the 50-Hz VAE latents and concatenated with the DiT input. The StepAudio VAE decoder is held fixed. This stage learns acoustic rendering independently of autoregressive token-prediction errors.




Each example contains a two-second VAE-latent context followed by a 30-second target segment. A segment at the beginning of a song uses an all-zero context; other segments use ground-truth VAE latents from the preceding two seconds. The music-token condition spans the target segment, while the short latent context provides local acoustic continuity. At inference time, the preceding generated latents replace the ground-truth context, following the chunked rendering procedure in section 2.4.




The VAE-rate and DiT-capacity comparisons in table 4 motivate the final 0.9B DiT with 50-Hz StepAudio VAE latents. After this stage, both the tokenizer and renderer are held fixed throughout LLM pretraining and post-training.








4.2 LLM Pretraining



The LLM in StepAudio 3 Music is initialized from a Mixture-of-Experts text language model and trained with a three-stage curriculum: large-scale pretraining, multi task mid-training, and high-quality Annealing. The curriculum first establishes alignment between lyrics and music, then teaches the model to use ABC notation as an explicit musical condition, and finally concentrates the training distribution on high-quality examples from the core creation tasks. The codec remains fixed throughout.




Training Corpus.



The pre-training corpus comprises more than 100 million songs, over 5 million hours of audio, and approximately one trillion tokens. It covers instrumental and full-song generation, lyrics recognition, music understanding, cover-song generation and vocal-to-mix generation. To strengthen explicit musical control, we additionally construct a large ABC corpus containing both music-to-ABC understanding examples and ABC-to-music generation examples.




The token counts reported for the three stages denote consumed training tokens rather than mutually exclusive corpus sizes. In particular, Stage 3 replays selected high-quality material from earlier distributions. Table 1 summarizes the principal optimization settings.




Table 1: LLM pretraining schedule for StepAudio 3 Music.
Token counts refer to training consumption; Stage 3 includes high-quality replay.


Stage	
Tokens	
Context	
Batch	
LR schedule	


Large-scale Pretraining	
600B	
16,384	
768	
 2.45\times 10^{-5} , constant	


Multi-task Mid-Pretraining	
500B	
32,768	
512	
 2.45\times 10^{-5}\!\rightarrow\!2.0\times 10^{-5} , cosine	


High-quality Annealing	
80B	
32,768	
512	
warm-up to  2.0\times 10^{-5} , then cosine to  2.0\times 10^{-6} 	






Stage 1: Large-Scale Pretraining.



Stage 1 trains the model on approximately 600B tokens across two principal tasks. Lyrics-to-music generation accounts for roughly 500B tokens, one third of which include general text-prompt annotations. The remaining 100B tokens are allocated to music-to-lyrics recognition, providing explicit alignment between linguistic content and the music-tok
  - rev_ev_3c330e9cceda55dda7d819ee · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [40000, 48000): en sequence. We use a sequence length of 16,384, a global batch size of 768, and a constant learning rate of  2.45\times 10^{-5} .






Stage 2: Multi-Task Mid-Pretraining.



Stage 2 extends the context length and broadens the training mixture to develop generation, understanding, and reference-conditioned capabilities. The model consumes approximately 500B tokens, with lyrics-to-music generation as the primary objective and music understanding and reference-conditioned tasks providing complementary supervision. The mixture allocates approximately 32% of tokens to standard music generation, 16% to ABC-CoT generation, 20% to music understanding, and 32% to the remaining tasks.




ABC-CoT is introduced at this stage to teach the two-pass generation procedure in section 2.2. Conditioned on the text prompt and lyrics, the model first produces an arrangement plan containing chords, tempo, time signature, number of bars, key, and an ABC sequence. It then generates discrete music tokens conditioned on that plan. The music-to-ABC task teaches the relationship between audio and symbolic musical structure, while ABC-to-music training teaches acoustic realization under an explicit notation condition. Together, these tasks give the LLM a structured basis for controlling melody, harmony, rhythm, and long-range form.




We use a sequence length of 32,768 and a global batch size of 512. The learning rate decays gradually from  2.45\times 10^{-5}  to  2.0\times 10^{-5}  following a cosine schedule.






Stage 3: High-Quality Annealing.



Stage 3 concentrates training on high-quality examples from three core tasks aligned with the target application: song generation, cover-song generation, vocal-to-mix generation. The training pool contains approximately 80B tokens. Examples are selected to balance quality and diversity and are kept disjoint from the subsequent supervised fine-tuning data.




We reinitialize the optimizer and warm up the learning rate to  2.0\times 10^{-5}  over 300 steps, followed by cosine decay to  2.0\times 10^{-6} . Training uses a sequence length of 32,768 and a global batch size of 512. We save checkpoints after 20B, 40B, 60B, and 80B consumed tokens and evaluate them on fixed core-task validation sets and general regression suites. We select the final checkpoint based on core-task validation performance, using the general regression results to assess retention of broader capabilities.








4.3 Post-Training



Post-training specializes the pretrained LLM for high-quality music creation and aligns its outputs with expert listening preferences. It consists of supervised fine-tuning (SFT) followed by Direct Preference Optimization (DPO). Automatic metrics are used for data filtering and evaluation, while expert pairwise preferences supply the final alignment signal. The task mixture is centered on lyrics-to-music generation, cover-song generation and vocal-to-mix generation.




For lyrics-to-music generation, the model produces a complete song from lyrics and a text prompt. Cover-song generation preserves the melody of a reference song while changing its style; Vocal-to-mix generation takes a dry vocal track as input and produces an instrumentally arranged full mix.




4.3.1 Supervised Fine-Tuning



The SFT corpus contains approximately 20B tokens. It includes both direct music-token generation and generation preceded by explicit ABC-CoT planning. The ABC-CoT subset retains the notation plan as context for the music-token sequence, reinforcing the connection between musical conditions and their acoustic realization. Table 2 summarizes the currently itemized task subsets and their conditioning formats.




Table 2: Composition of the supervised fine-tuning corpus.
The listed subsets collectively contain approximately 20B tokens. Token counts are approximate.


Subset	
Tokens	
Principal conditioning	


Lyrics-to-music	
6B	
Lyrics and text prompt	


Instrumental generation	
2B	
text prompt	


Lyrics-to-music with ABC-CoT	
4B	
Lyrics, text prompt, and arrangement plan	


Instrumental generation with ABC-CoT	
2B	
text prompt and arrangement plan	


Cover-song generation	
4B	
Reference song	


Vocal-to-mix generation	
2B	
Dry vocal track	




For general music-generation examples, we group samples by genre and rank them within each group using the SongBench Musicality score [25]. This procedure retains highly musical examples without allowing high-resource genres to dominate the selection. SFT uses a global batch size of 256 and a cosine learning-rate schedule from  2\times 10^{-5}  to  2\times 10^{-6} .






4.3.2 Reinforcement Learning



For preference alignment, we apply DPO [26] directly to the SFT checkpoint using an offline dataset of pairwise expert preferences. The preferred and dispreferred responses share the same generation conditions, so the optimization learns to favor outputs judged better under matched creative instructions.




The preference dataset is constructed from approximately 500 prompts selected for balanced coverage. For each prompt, we create four caption–lyrics conditioning instances and sample four audio candidates from each instance. Music annotation experts listen to and rank the candidates, considering overall musicality, melodic and harmonic coherence, condition adherence, vocal performance, and perceptual quality. Within each candidate group, we select the pair with the largest preference gap: the higher-ranked sample becomes the chosen response, and the lower-ranked sample becomes the rejected response. This procedure yields approximately 2,000 preference pairs for DPO training.




By learning under matched caption–lyrics conditions, DPO encourages the model to increase its relative preference for higher-quality candidates. Expert rankings provide a signal for perceptual distinctions that are difficult to express through existing automatic metrics. The alignment objective targets instruction following, musical coherence, and overall listening quality; its incremental effect is reserved for the controlled comparisons in table 5.










5 Evaluation



We evaluate StepAudio 3 Music through complementary objective and subjective assessments. Objective evaluation uses SongBench [25] for fine-grained musical quality, AudioBox-Aesthetics [27] for perceived content and production quality, and MuQ-MuLan similarity [28] for caption–music alignment. Subjective evaluation uses the Vocals leaderboard of Artificial Analysis Music Arena [29], an independent blind-comparison benchmark. We additionally examine the contributions of acoustic rendering, preference optimization, and inference-time musical planning. These evaluations characterize generation quality; they do not directly measure adherence to individual ABC notes, chords, or bars.




5.1 Evaluation Setup



The main objective comparison uses evaluator-appropriate common subsets from two tracks of our generation benchmark. AudioBox-Aesthetics and MuQ-MuLan are evaluated on the lyrics-to-song track, which contains 360 conditions. We report the fixed common subset of 339 conditions for which all systems in the original seven-system evaluation produced valid audio. SongBench is evaluated on the 316 vocal conditions in the common subset of the mixed prompt-generation track; instrumental items are omitted because SongBench’s singing-related dimensions are not defined for them. Every system receives the same condition and generates one complete sample per item. Outputs missing at inference time are removed before forming the common subsets; evaluation itself produced no failed or null records.




We report comparisons with four commercial systems: Suno V5.5, Suno V5, Mureka V9, and MiniMax Music 3. The reported scores retain the original common subsets without recomputing them for the selected systems. Baseline outputs are collected through their public product interfaces within a common evaluation window; we do not assume that their service-side inference 
  - rev_ev_f2eeb5ce8f250363d20341f9 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [48000, 56000): configurations can be reproduced locally. We use the default generation settings without system-specific prompt tuning.




For the main comparison, StepAudio 3 Music uses the checkpoint obtained after SFT followed by DPO, with a sampling temperature of 0.9 and top- p  of 0.95. The planning and editing experiments below distinguish the Direct, ABC-CoT, and ABC-CoT + LLM Editing inference modes using the DPO model. For objective evaluation, the same decoding and preprocessing pipeline is applied to every system, after which each evaluator receives the sample rate and channel layout required by its documented implementation. The arena evaluation follows the normalization and delivery procedure of Artificial Analysis rather than this internal preprocessing pipeline.




Entries in the main comparison are arithmetic means over the common subset stated for the corresponding evaluator. For MuQ-MuLan, the text input is the English prompt field, with the original prompt used only as a fallback; model-rewritten prompts are never used for scoring. Because the evaluators operate on different subsets and scales, comparisons are made between systems within a metric, not across metric families or benchmark tracks.






5.2 Objective Evaluation



SongBench predicts scores on a 1–10 scale along seven dimensions: Melody, Arrangement, Musicality, Vocal, Instrumental, Mixing, and Structure. The Musicality dimension captures holistic artistic impact and listening pleasure.




AudioBox-Aesthetics predicts four axes on a 1–10 scale: Content Enjoyment (CE), Content Usefulness (CU), Production Quality (PQ), and Production Complexity (PC). Higher values are better for CE, CU, and PQ. PC is descriptive: it measures the complexity of the audio scene in terms of its constituent audio components, rather than the technical quality or artistic merit of the music. Higher PC indicates a more complex scene, not necessarily better audio.




MuQ-MuLan maps music and text into a joint embedding space. We report its music–text similarity as a proxy for caption adherence; higher values indicate stronger alignment.




Table 3: Objective evaluation on common benchmark subsets. Caption adherence and AudioBox-Aesthetics are reported on 339 lyrics-to-song conditions; SongBench is reported on 316 vocal conditions. Values are means. Bold and underlining indicate the best and second-best scores, respectively, for metrics where higher is better. Production Complexity is descriptive and is not ranked. The dashed line separates StepAudio 3 Music from the comparison systems.


Metric	


StepAudio 3
Music
	


Suno
V5.5
	


Suno
V5
	


Mureka
V9
	


MiniMax
Music 3
	


Caption adherence [28]
 (music–text similarity;  n=339 )	


MuQ-MuLan  \uparrow 	
0.4465	
0.4437	
0.4287	
0.3752	
0.3703	


AudioBox-Aesthetics [27]
 (1–10;  n=339 )	


Content Enjoyment  \uparrow 	
7.7086	
7.5646	
7.6823	
7.4363	
7.5654	


Content Usefulness  \uparrow 	
8.0052	
7.9584	
7.8745	
7.6692	
7.8677	


Production Quality  \uparrow 	
8.3868	
8.2988	
8.2975	
8.0086	
8.2976	


Production Complexity	
6.5595	
6.5445	
6.5018	
6.6607	
6.3936	


SongBench [25]
 (1–10;  n=316 )	


Melody  \uparrow 	
6.5394	
6.4980	
6.6215	
6.8121	
6.4577	


Arrangement  \uparrow 	
6.9122	
6.8527	
6.8585	
7.1490	
6.6356	


Vocal  \uparrow 	
7.0172	
6.7785	
7.0412	
7.3486	
7.0120	


Instrumental  \uparrow 	
7.0086	
6.8570	
6.8934	
7.1370	
6.6955	


Mixing  \uparrow 	
6.7284	
6.8144	
6.8233	
6.9700	
6.5924	


Structure  \uparrow 	
6.5544	
6.5141	
6.5440	
6.8821	
6.3158	


Musicality  \uparrow 	
5.7465	
5.5886	
5.6966	
5.9382	
5.5558	




StepAudio 3 Music obtains the highest Content Enjoyment (7.7086), Content Usefulness (8.0052), and Production Quality (8.3868) scores under AudioBox-Aesthetics, as well as the highest MuQ-MuLan similarity (0.4465). SongBench yields a different ranking, with Mureka V9 leading its individual dimensions in this comparison. These results support strong perceived quality and caption alignment without implying uniform leadership across evaluator families. This distinction is consistent with our premise that musical organization and acoustic rendering quality are related but separate objectives.




Figure 1 summarizes the relative performance profiles of the evaluated systems across the objective metrics in Table 3, with StepAudio 3 Music highlighted in purple.






5.3 Subjective Evaluation



Artificial Analysis Music Arena evaluates systems through blind pairwise comparisons of tracks generated from the same prompt. Its Quality Elo is fitted with a Bradley–Terry maximum-likelihood model and then rescaled to an Elo-like range; the leaderboard also reports 95% confidence intervals. Before comparison, tracks are normalized toward  -16  LUFS, capped at  -1  dBTP, and stripped of provider metadata while preserving the original channel layout [29].




The arena and the internal objective evaluation differ in sample composition and task format. The internal set supplies fixed lyrics and captions, whereas the arena uses a curated prompt pool supplemented with reviewed user submissions and asks each system to generate its own lyrics. Consequently, the two evaluations provide complementary evidence but should not be treated as direct replications of one another.




5.3.1 Artificial Analysis Benchmark Results



Figure 6 presents the supplied Artificial Analysis (AA) Music Arena Vocals leaderboard snapshot. StepAudio 3 Music achieves a Quality Elo of 1105, ranking fourth among the systems shown. These results were obtained by directly evaluating the model without any adaptation to AA prompts. The figure reproduces the supplied preliminary results.



 Refer to caption 
Figure 6: Artificial Analysis Music Arena Vocals leaderboard. Supplied preliminary benchmark results based on blind preference votes. StepAudio 3 Music obtains a Quality Elo of 1105 through direct evaluation, without any adaptation to AA prompts.






5.4 Ablation Studies



We examine the system at three levels: acoustic rendering, preference optimization, and inference-time musical planning. Following the detokenizer analysis, we compare SFT with DPO to assess the post-training gains, then use the DPO model to investigate ABC-CoT planning and LLM-based plan editing.




5.4.1 Music Detokenizer Scaling



We report the reconstruction results for the VAE and DiT configurations
described in section 2.4. Direct VAE reconstruction and
token-conditioned rendering are evaluated separately; the DiT comparison
holds the tokenizer fixed and uses ground-truth music tokens.




Table 4: Ablations of the music detokenizer.
Results are reported as mean  \pm  standard deviation over 54 audio segments. Lower MCD, MS-Mel-L1, and MS-STFT-L1 are better; higher SI-SNR, SDR, and UTMOS are better. Direct VAE reconstruction and token-conditioned detokenization are reported as separate experiment groups; UTMOS is reported only for the latter.



Model	
Latent rate	
MCD  \downarrow 	
MS-Mel-L1  \downarrow 	
MS-STFT-L1  \downarrow 	
SI-SNR  \uparrow 	
SDR  \uparrow 	
UTMOS  \uparrow 	


Direct VAE reconstruction	


StepAudio VAE (25 Hz)	
25 Hz	
 4.79\pm 1.31 	
 0.96\pm 0.12 	
 0.51\pm 0.31 	
 4.21\pm 4.01 	
 5.54\pm 2.96 	
–	


StepAudio VAE (50 Hz)	
50 Hz	
 3.59\pm 1.32 	
 0.88\pm 0.11 	
 0.42\pm 0.26 	
 7.68\pm 4.23 	
 8.57\pm 3.53 	
–	


Token-conditioned detokenization with the StepAudio VAE (50 Hz)	


0.9B DiT	
50 Hz	
 \mathbf{5.48\pm 1.12} 	
 \mathbf{1.32\pm 0.27} 	
 \mathbf{0.24\pm 0.07} 	
 \mathbf{-19.49\pm 9.06} 	
 -2.97\pm 1.16 	
 \mathbf{3.45\pm 0.60} 	


4B DiT	
50 Hz	
 6.72\pm 0.90 	
 1.63\pm 0.31 	
 0.27\pm 0.11 	
 -23.27\pm 12.23 	
 \mathbf{-2.47\pm 1.08} 	
 3.07\pm 0.45 	


8B DiT	
50 Hz	
 7.42\pm 1.33 	
 1.89\pm 0.33 	
 0.33\pm 0.17 	
 -21.38\pm 9.95 	
 -3.05\pm 1.07 	
 3.20\pm 0.42 	








5.4.2 Preference Optimization



We first evaluate the effect of Direct Preference Optimization (DPO) by comparing the supervised fine-tuned (SFT) model with its DPO-refined coun
  - rev_ev_e8a9ec9505b60b37f576e7a9 · wrk_184a1dbc4cc31977461a6d2b · parsed_6a4793e583799e5d039afff3 [56000, 64000): terpart. Table 5 reports results across SongBench, AudioBox-Aesthetics, and MuQ-MuLan.




Table 5: Effect of DPO after supervised fine-tuning. SB denotes SongBench, and SB-Mean is the mean over its seven dimensions. CE and PQ are the Content Enjoyment and Production Quality axes of AudioBox-Aesthetics. Higher values are better for all reported metrics.


Configuration	
SB-Musicality  \uparrow 	
SB-Mean  \uparrow 	
CE  \uparrow 	
PQ  \uparrow 	
MuQ-MuLan  \uparrow 	


SFT	
5.6395	
6.5445	
7.6259	
8.2700	
0.4157	


  + DPO (final)	
5.7465	
6.6438	
7.7086	
8.3868	
0.4465	




The DPO model achieves higher scores on all five reported metrics. SongBench Musicality increases from 5.6395 to 5.7465, while the mean over its seven dimensions rises from 6.5445 to 6.6438 (+0.0993). AudioBox-Aesthetics Content Enjoyment and Production Quality improve from 7.6259 to 7.7086 and from 8.2700 to 8.3868, respectively. MuQ-MuLan similarity also increases from 0.4157 to 0.4465. Together, these results indicate improvements in musical quality, perceived audio quality, and caption alignment following preference optimization. We use the DPO model as the starting point for the planning and editing experiments below.






5.4.3 ABC-CoT Planning and LLM-Based Plan Editing



Building on the DPO model, we investigate whether explicit musical planning and subsequent plan refinement can further improve generation quality. We compare three inference modes: Direct, which generates music without an explicit ABC-CoT plan; ABC-CoT, which generates a symbolic plan before music-token generation; and ABC-CoT + LLM Editing, which applies one round of editing by a text-based LLM to the generated plan. The editing stage refines rhythmic organization, chord progressions, and instrumentation, aiming to produce richer arrangements that better match the intended musical context. The revised ABC-CoT is then supplied to the same DPO model as a prefix for subsequent music-token generation.




Table 6: SongBench results for direct generation, ABC-CoT planning, and LLM-edited ABC-CoT planning using the DPO model. Scores are reported on a 1–10 scale; higher is better. Mean is the arithmetic average over the seven dimensions. Bold indicates the highest value in each row.


Dimension	
Direct	
ABC-CoT	
ABC-CoT + LLM Editing	


Melody	
6.5394	
6.6054	
6.6454	


Arrangement	
6.9122	
6.9320	
7.0211	


Vocal	
7.0172	
7.0256	
7.0282	


Instrumental	
7.0086	
7.0122	
7.0396	


Mixing	
6.7284	
6.7698	
6.8483	


Structure	
6.5544	
6.5868	
6.6411	


Musicality	
5.7465	
5.7676	
5.8300	


Mean	
6.6438	
6.6713	
6.7220	




As shown in table 6, ABC-CoT alone improves all seven SongBench dimensions, increasing the mean score from 6.6438 to 6.6713 (+0.0275). The gains are modest, particularly for Instrumental and Vocal. One possible explanation is that the model has not been extensively trained on explicit music-theoretic knowledge, which may limit the quality of its self-generated plans. Explicit planning provides a structured basis for generation, but its effectiveness also depends on the musical quality of the plan itself.




LLM-based editing yields a larger additional improvement, raising the mean score from 6.6713 to 6.7220 (+0.0506). The edited-plan mode improves all seven dimensions relative to ABC-CoT alone and achieves a total mean improvement of 0.0781 over Direct generation. Mean-score differences are computed before rounding. Compared with Direct, the largest absolute gains are observed in Mixing (+0.1199), Arrangement (+0.1089), and Melody (+0.1060), with further improvements in Structure (+0.0867) and Musicality (+0.0835).




These results suggest that refining the intermediate plan can help realize the benefits of explicit musical planning. ABC notation provides a readable and editable score representation through which a text-based LLM can apply music-theoretic knowledge to refine musical decisions before acoustic synthesis. By conditioning on the revised plan, the music model can translate the resulting arrangement into audio, connecting improvements in symbolic planning with improvements in generated music. Our qualitative listening observations are consistent with the measured gains, suggesting more appropriate arrangements and more enjoyable musical results. Together, these findings support interpretable symbolic plans as an interface for incorporating musical knowledge and guiding high-quality music synthesis.








5.5 Evaluation Limitations



SongBench is also used to filter the SFT data, so its evaluation scores are not fully independent of data selection. DPO is trained on expert pairwise preferences; the reported automatic metrics are used for filtering and evaluation. The third-party blind arena provides complementary external evidence, but it does not directly validate the ablation results because its prompts, outputs, and voters differ from those of the internal evaluation.




The main objective comparison uses one generation per condition and therefore does not measure variation across sampling seeds. Retaining the original common subsets ensures like-for-like comparisons but excludes conditions for which any system failed to produce valid audio. Baselines are evaluated through hosted services, whose complete service-side inference configurations are not available for local reproduction.




The reported subsets primarily evaluate vocal and lyrics-conditioned music generation; they do not by themselves establish comparative performance for instrumental generation, cover-song generation, or vocal-to-mix generation. These capabilities require separate task-specific evaluations. Likewise, caption similarity and overall music quality do not establish note-level or bar-level adherence to ABC notation. The planning and editing comparison in section 5.4.3 assesses complete inference workflows; isolating the contribution of each component requires a controlled comparison. The proposed role of music-theoretic knowledge is an interpretation of the observed results, and the qualitative listening observations do not constitute a separate controlled listening study.








6 Conclusion



We introduced StepAudio 3 Music, a large-scale, long-form music generation model that supports explicit musical planning and open-domain text-controlled generation. The system combines a predictable music-token representation, a MoE autoregressive model, and a continuous acoustic renderer, supporting complementary forms of control through text, notation, and task-specific references.




In controlled 25-Hz comparisons, multi-codebook RVQ preserves more acoustic detail, whereas single-codebook VQ supports more stable autoregressive generation. Guided by these results, the StepAudio Music Tokenizer uses a 50-Hz, 65536-entry single codebook, with finer temporal resolution while retaining a single prediction stream. Self-supervised and multi-task training preserves structured musical content and reconstruction-relevant information. A flow-matching DiT predicts continuous StepAudio VAE latents, and our VAE decoder renders the resulting acoustic detail into 48-kHz waveform audio.




For explicit planning, the MoE model uses ABC-CoT to express an intermediate arrangement before predicting music tokens. This provides a readable, temporally organized context for melody, harmony, rhythm, and form. A progressive curriculum develops broad text- and reference-conditioned generation alongside this planning capability, followed by SFT for task execution and DPO for alignment with expert listening preferences. In objective comparisons, StepAudio 3 Music obtains the strongest AudioBox Content Enjoyment, Content Usefulness, and Production Quality scores and the highest MuQ-MuLan similarity among the evaluated systems, while remaining competitive on SongBench.




Complex arrangements, very long temporal dependencies, vocal naturalness, and high-frequency reconstruction remain areas for improvement. Future work will stren
  - rev_ev_6c1856b93a60a33715fb1dfe · wrk_97b75cdbbdfb502c77b77893 · parsed_c5c49d78469fbebf41fc44ea [0, 8000): 
Rethinking Music Tokenization: A Semantic Codec toward High-Fidelity LLM
Music Generation







Thanks: * Corresponding author.



Huakang Chen2,
Guobin Ma2,
Yuepeng Jiang2,
Dake Guo2,
Jingbin Hu2,
Hanke Xie2,

Wenhao Li2,
Lingxin Xiong3,
Jian Zhao3,
Zhonglin Jiang3,
Yong Chen3,
Lei Xie2,
Pengcheng Zhu*4

Affiliation: 

Affiliation: 2Audio, Speech and Language Processing Lab (ASLP@NPU), 

School of Software, Northwestern Polytechnical University, Xi’an, China

Affiliation: 3Geely Automobile Research Institute (Ningbo) Company Ltd, Ningbo, China

Affiliation: 4WeNet Open Source Community

Affiliation: huakang@mail.nwpu.edu.cn, zpcoftts@gmail.com



Abstract

    
Discrete audio tokenization has become the critical interface between raw waveforms and autoregressive modeling in recent music generation. As a result, music tokenizers must simultaneously support high-fidelity reconstruction and produce discrete sequences that remain amenable to language modeling. Existing reconstruction-oriented tokenizers often mix musical structure with fine acoustic details, producing high-entropy tokens that are hard to model. In contrast, semantics-guided alternatives are designed for speech and do not fit music well, often hurting reconstruction quality.
We address these trade-offs by rethinking music tokenization around a measurable notion of music semantic content grounded in downstream Music Information Retrieval tasks.
Guided by this definition, we propose MuSeC, a music semantic codec that factorizes semantic and acoustic content directly from mixed signals without source separation. MuSeC preserves information required for high-fidelity reconstruction while producing more LM-friendly discrete units. Empirically, it improves reconstruction quality and yields more predictable token sequences, providing a practical foundation toward high-fidelity LLM music generation. Demos are available at https://longwaytog0.github.io/MuSeC/.

  



Index Terms: 
music codec, music semantic, self-supervised learning, music information retrieval.




I Introduction



Recent progress in speech and music generation has increasingly converged on a three-stage language-model (LM) pipeline of discretization, modeling, and synthesis: a tokenizer maps waveform audio to discrete units, an autoregressive LM models the resulting sequences, and a vocoder or diffusion-based decoder renders the final waveform. As LM capacity and training practice continue to mature, generation quality is increasingly bounded by the tokenization stage, since the discrete representation jointly determines the LM’s predictability and the fidelity attainable after decoding.




A central difficulty in audio tokenization is balancing reconstruction fidelity with LM predictability [1, 2]. Conventional neural codecs [3, 4, 5] optimize perceptual reconstruction and tend to produce high-entropy token sequences that faithfully capture fine-grained acoustic detail but are difficult for an LM to model. Semantic-guided tokenizers mitigate this mismatch by aligning discrete units with higher-level content—e.g., through auxiliary automatic speech recognition objectives or constraints derived from self-supervised learning (SSL) representations—which reduces LM perplexity while retaining reconstruction quality [6, 7]. Extending this recipe to music is markedly harder: music exhibits richer polyphony, denser rhythmic organization, and broader timbral diversity, and vocals are typically entangled with accompaniment within a single mixture. This not only complicates the modeling of mixed signals but, more fundamentally, obscures what should count as musically meaningful content in the first place.




Prior efforts to bring semantic-guided tokenization to music [8, 9, 10] largely inherit speech-centric notions of semantics. In doing so, they either retain speech-derived constraints that do not adequately capture musical structure, shift the tokenizer’s role from reconstruction toward generation, or rely on explicit stem separation that incurs irreversible information loss in the mixture. These limitations suggest that progress requires rethinking music tokenization itself, around two questions. First, what constitutes music semantic content in a way that is well-defined and measurable, rather than inherited from speech-centric assumptions. Second, can the semantic and acoustic content of music be factorized within a single mixed signal—without source separation—while preserving high-fidelity reconstruction and yielding discrete units amenable to LM modeling.




We address the first question by grounding music semantic content in measurable musical competencies: we operationalize it through the performance of music SSL representations on a suite of Music Information Retrieval (MIR) tasks [11, 12], and use layer-wise probing to locate semantic-rich layers within SSL backbones [13, 14]. Building on this definition, we introduce MuSeC (Music Semantic Codec), a reconstruction-oriented codec that factorizes semantic and acoustic components without source separation. MuSeC treats SSL-derived semantic content as a structural backbone for music and reconstructs the waveform by complementing it with an acoustic token stream that captures acoustic detail, achieving high reconstruction quality while yielding discrete units that are more favorable for LM modeling.




Our contributions are threefold. First, we propose a measurable, MIR-grounded definition of music semantic content, together with a probing-based procedure for identifying semantic-rich SSL layers, moving beyond speech-inherited assumptions. Second, we introduce MuSeC, a single-model music semantic codec that factorizes the semantic and acoustic content of mixed music without source separation, while remaining focused on quantization and reconstruction. Third, we provide empirical evidence that this factorization relaxes the usual tension between reconstruction fidelity and LM predictability, improving reconstruction quality while producing more LM-friendly tokens. We will also release training code and model weights to support reproducibility.






II Related Work



Neural Audio Codecs Neural audio codecs compress continuous waveforms into discrete acoustic tokens while reconstructing high-fidelity audio, and most follow the VQ-GAN [15] paradigm, in which a VQ-VAE-style [16] encoder–quantizer–decoder is trained together with adversarial discriminators for perceptual quality. SoundStream [5] introduced residual vector quantization (RVQ) to improve quantization efficiency, EnCodec [3] added recurrent layers to strengthen compression, and DAC [4] further improved fidelity through better quantizer and discriminator design. A parallel line of single-codebook codecs, including WavTokenizer [17] and BigCodec [18], replaces multi-layer quantizers with a single codebook to reach ultra-low bitrates and simplify downstream modeling. Optimized primarily for reconstruction, however, these codecs lack explicit semantic constraints and thus produce high-entropy token streams whose fine acoustic detail is hard for an autoregressive LM to model [6, 7].




Codec with Semantic Supervision To make tokens more predictable, a growing body of work injects semantic structure into the discrete units, differing mainly in how semantics enter the codec. SpeechTokenizer [1] distills SSL features (from HuBERT [20]) into the first RVQ level, and Mimi [21] similarly distills WavLM [22] features into a dedicated semantic quantizer, so that the leading tokens carry semantics while later levels refine acoustic detail; CosyVoice [23] instead derives supervised semantic tokens from an ASR encoder. Rather than distillation, SemantiCodec [24], X-Codec [25], and XY-Tokenizer [26] explicitly inject or fuse pre-trained semantic features with acoustic embeddings before quantization, and recent benchmarks confirm that such constraints lower LM perplexity while retaining reconstruction quality [6, 7]. These meth
  - rev_ev_82b83c942e40f4874686713a · wrk_97b75cdbbdfb502c77b77893 · parsed_c5c49d78469fbebf41fc44ea [8000, 16000): ods, however, are developed for speech, where semantic content is largely captured by phonetic or ASR targets, which may not adequately capture what is semantically salient in music.




Music Codecs Adapting these ideas to music has followed three routes. (i) Retraining a speech-oriented codec on music data, as in YuE [8]; because the semantic constraint still derives from speech-centric SSL objectives [22, 20], it may not capture musical structure in complex mixtures. (ii) Quantize-then-generate, as in LeVo [9] and HeartMuLa [27], which directly quantize music SSL representations—such as those from MERT [13] and MuQ [14]—and delegate waveform rendering to a diffusion decoder; this eases the LM’s modeling burden but shifts the tokenizer from quantization-and-reconstruction toward quantization-and-generation. (iii) Stem-wise tokenization, as in DUO-TOK [10], which treats vocals as the semantic stream and accompaniment as the acoustic stream; the explicit decomposition attains low perplexity but degrades reconstruction, consistent with the irreversible information loss incurred when separating tightly coupled sources. MuSeC departs from all three: it retains a reconstruction-oriented objective on the mixed signal and factorizes semantic and acoustic content without any source separation.



 Refer to caption 
Fig. 1: Layer-wise evaluation of SSL representations on different MARBLE tasks. WavLM is included as a speech-SSL reference to illustrate the speech–music semantic gap.




III MuSeC



III-A Music Semantic Content



Music is inherently more complex than speech. Its vocal component exhibits richer prosody and rhythmic patterns that convey nuanced affect, while accompaniment introduces additional musical structure such as harmony and key, giving rise to diverse genres and styles. Moreover, vocals and accompaniment are tightly coupled in real music. Therefore, defining music semantic content must go beyond speech-like vocal content and account for musically salient information embedded in both accompaniment and vocal–accompaniment interactions.




Layer-wise analyses of speech SSL models such as wav2vec 2.0 [19], HuBERT [20], and WavLM [22] offer a useful starting point: they reveal a consistent hierarchy in which shallow layers tend to encode low-level acoustic properties, whereas deeper layers capture more semantic, content-related information. Motivated by this, we conduct a layer-wise probing study of music SSL representations to examine whether music exhibits a similar hierarchy and, if so, what constitutes its semantic and acoustic content.




Fig. 2: Overview of MuSeC. A frozen SSL encoder + k-means provides semantic tokens; an acoustic RVQ stream captures fine-grained acoustics. The two streams are concatenated and decoded for high-fidelity reconstruction.


Given an SSL encoder with  L  layers, we extract layer-wise features  \mathbf{z}_{\ell}  from each layer  \ell\in\{1,\ldots,L\}  and train lightweight task-specific predictors on top of frozen features. The resulting layer-wise performance trajectories indicate where different musical attributes emerge along the representation hierarchy. We evaluate three music-oriented SSL backbones: MERT [13], MuQ [14], and the BEST-RQ version of MuEncoder used in LeVo. To further investigate the differences between music semantic content and speech semantic content, we additionally include WavLM [22] as a speech-SSL reference.




Since our focus is on tokenization for music generation rather than music understanding, we concentrate on score-level and high-level description tasks and omit performance-level and acoustic-level tasks in MARBLE. Specifically, we evaluate music tagging (MTT/AP), genre classification (GTZAN/Genre), emotion recognition (EMO/R2A), key detection (GS/Key), beat tracking (GTZAN/Beat), chord estimation (GuitarSet/Chords), and lyrics transcription (Lyrics). Figure 1 summarizes the evaluation results; due to space, GTZAN/Beat is omitted from the figure, and it exhibits a trend consistent with GS/Key and GuitarSet/Chords.




The evaluation results reveal a clear stratification of music SSL models. Most MIR tasks exhibit a unimodal layer-wise profile, in which performance improves from shallow to middle layers and then converges or declines, indicating a progression from local signal properties to more abstract musical factors. Score-related attributes, such as key and beat, often peak earlier, consistent with their reliance on local regularities and their closer alignment with the structural scaffold of the signal. In contrast, high-level description tasks, including tagging, genre, and emotion, tend to peak in middle-to-deep layers, suggesting that these layers encode more global descriptors. Lyrics transcription behaves differently, since it is dominated by speech semantics and exhibits a distinct depth trend, with performance continuing to improve toward deeper layers rather than peaking in the middle layers as in most music-oriented tasks. In comparison, the speech-SSL reference WavLM consistently lags behind the music SSL models across all tasks in Fig. 1, suggesting limited generalization from speech-pretrained representations to music and underscoring the need for music-specific semantic representations. This stratification answers our two questions: music does exhibit a speech-like hierarchy, and it grounds a measurable definition of musical content. We take the shallow-peaking score attributes (key, beat, and chord) as music acoustic content, which forms the structural scaffold of the signal, and the deeper-peaking global descriptors (tagging, genre, and emotion) together with lyrics as music semantic content.




Guided by this definition, we select the backbone that best encodes music semantic content. Since generation is conditioned on tags and lyrics, and LeVo BEST-RQ leads on both tagging-related tasks and lyrics transcription, we adopt LeVo BEST-RQ as the semantic backbone for MuSeC.




TABLE I: Main results. Arrows indicate whether higher ( \uparrow ) or lower ( \downarrow ) is better. Best results are in bold.



Codec	
 


Token

Rate
	
 


Codebook

Size
	
MTT	
Chords	
Lyrics	
LM Top- k  Acc	
LM	
Reconstruction	


 


AP \uparrow 
	
 


AUC \uparrow 
	
 


Acc \uparrow 
	
 


Score \uparrow 
	
 


Top-1 \uparrow 
	
 


Top-5 \uparrow 
	
 


Top-10 \uparrow 
	
 


PPL \downarrow 
	
 


PESQ \uparrow 
	
 


STOI \uparrow 
	
 


Mel  L_{1}  \downarrow 
	


XCodec-YuE	
 


50
	
 


8 \times 1024
	
0.347	
0.884	
0.348	
0.352	
0.498	
0.783	
0.882	
6.884	
1.642	
0.617	
1.905	


MuCodec-LeVo	
 


25
	
 


1 \times 16385
	
0.294	
0.865	
0.264	
0.387	
0.391	
0.577	
0.662	
1.575	
1.167	
0.375	
1.419	


MuSeC	
 


25
	
 


1 \times 2048 + 8 \times 1024
	
0.344	
0.892	
0.298	
0.425	
0.628	
0.889	
0.932	
1.613	
1.714	
0.621	
0.984	


MuSeC	
 


25
	
 


1 \times 2048 + 16 \times 1024
	
0.346	
0.894	
0.365	
0.490	
0.651	
0.905	
0.955	
1.694	
2.201	
0.683	
0.883	








III-B Architecture



As shown in Fig. 2, MuSeC consists of a semantic encoder, an acoustic encoder–decoder with residual quantization, and an adversarial discriminator suite. Both streams operate at a frame rate of 25 Hz, so their tokens are frame-synchronous by construction.




Semantic Encoder Inspired by LongCat-Audio-Codec [28], the semantic encoder uses a frozen SSL model followed by a  k -means quantizer that maps layer-wise SSL representations into discrete semantic units. Guided by the probing analysis in Sec. III-A, which localizes semantic-rich representations to the intermediate layers of LeVo BEST-RQ, we restrict the search to candidate layers  \{3,6,9\}  and cross-validate them against cluster sizes  \{1024,2048,4096\} , selecting the configuration that best reconstructs audio from the quantized features alone. This yields SSL layer 6 with 2048 clusters, producing one semantic token per 25 Hz frame.




Acoustic Encoder and Decoder The acoustic encoder consists of a lightweight causal convo
  - rev_ev_cdd41847a87f29020fd7dab0 · wrk_97b75cdbbdfb502c77b77893 · parsed_c5c49d78469fbebf41fc44ea [16000, 24000): lutional front-end, a Transformer backbone, and a Residual Vector Quantization (RVQ) module. Following Mimi [21], the causal convolutional stem performs streaming-compatible downsampling by a factor of 960, mapping the 24 kHz stereo waveform to frame-level latents at 25 Hz. We use a sliding-window Transformer to model temporal dependencies with bounded complexity on long music sequences. The decoder mirrors this design with a sliding-window Transformer and a causal convolutional upsampling network. Because the acoustic stream shares the 25 Hz frame rate of the semantic stream, the two are frame-synchronous, and their quantized features are simply concatenated channel-wise, without any resampling or alignment, before being decoded into the reconstructed waveform  \hat{x} .




Residual Vector Quantization We use RVQ for the acoustic stream with codebook size 1024, 32 residual codebooks, and embedding dimension 1024. During training, we apply stochastic codebook dropout: we sample a truncation depth  m\sim\mathcal{U}\{9,\dots,32\}  from the last three quarters of the codebooks and drop all subsequent ones, encouraging information to be compressed into the earlier stages so that the acoustic stream degrades gracefully under codebook truncation. At inference time, we retain the first 16 codebooks to form the acoustic tokens. MuSeC thus emits one semantic and 16 acoustic tokens per 25 Hz frame.




Discriminator For adversarial training, we use a DAC-style discriminator [4] (MPD + MRD) together with a multi-scale subband CQT discriminator (MSS-CQT) [29]. Their adversarial and feature-matching losses are combined with reconstruction losses to improve perceptual quality.






III-C Multi-stage training



MuSeC is trained in three stages that decouple codebook construction, token learning, and final rendering.




Stage 1: Semantic Codebook We fit  k -means on frozen SSL features to build the semantic codebook, done offline so that the acoustic stream has a stable, fixed semantic vocabulary to build upon.




Stage 2: Codec Training We train the full codec with the semantic tokenizer fixed, learning the acoustic encoder, RVQ, and decoder for waveform reconstruction. Keeping the semantic tokenizer frozen forces the acoustic RVQ to encode only the information absent from the semantic stream, which drives the factorization of semantic and acoustic content without an explicit disentanglement objective.




Stage 3: Decoder Super-Resolution We freeze the encoders and codebooks and retrain only the decoder on high-quality 48 kHz audio, filtered by AudioBox [30] and SongEval [31]. Doubling the upsampling ratio, the decoder renders the fixed 25 Hz tokens at 48 kHz: the discrete representation stays fixed while the decoder specializes in high-fidelity, high-sample-rate synthesis.






III-D Training objective



MuSeC is trained with reconstruction and adversarial objectives. Let  x  be the ground-truth waveform and  \hat{x}  the reconstruction. The total generator loss is




	
 \displaystyle\mathcal{L}_{G} 	
 \displaystyle=\lambda_{\text{stft}}\mathcal{L}_{\text{MR-STFT}}(x,\hat{x})+\lambda_{\text{stereo}}\mathcal{L}_{\text{SD-STFT}}(x,\hat{x})+\lambda_{\text{c}}\mathcal{L}_{\text{commit}} 	
	


	
	
 \displaystyle\quad+\lambda_{\text{adv}}\mathcal{L}_{\text{adv}}(\hat{x})+\lambda_{\text{fm}}\mathcal{L}_{\text{fm}}(x,\hat{x}). 	
	
(1)	


Here,  \mathcal{L}_{\text{MR-STFT}}  is the multi-resolution STFT loss and  \mathcal{L}_{\text{commit}}  is the RVQ commitment loss; the RVQ codebooks are updated via exponential moving average (EMA), while  \mathcal{L}_{\text{commit}}  keeps the encoder outputs close to the selected codewords.  \mathcal{L}_{\text{SD-STFT}}  is a stereo sum-and-difference STFT loss computed on the sum (mid) and difference (side) channels, which encourages the decoder to preserve the stereo image rather than only the mono content, an aspect that matters for music. The adversarial term  \mathcal{L}_{\text{adv}}  and the feature-matching term  \mathcal{L}_{\text{fm}}  are computed over the two discriminators described above (DAC-style and MSS-CQT), with  \mathcal{L}_{\text{adv}}  taking the least-squares form and  \mathcal{L}_{\text{fm}}  the  L_{1}  distance between their intermediate feature maps. Unless otherwise noted, all loss weights are set to  1  and were not tuned, indicating that MuSeC does not rely on careful loss balancing.




TABLE II: Ablation results. S1A16 uses 1 semantic codebook and 16 acoustic codebooks; S0A16 keeps the semantic branch but disables semantic tokens; A16 removes the semantic branch. LeVo BEST-RQ (Kmeans) denotes the selected SSL layer after  k -means quantization and is reported as a semantic reference.



Codec	
MTT	
Chords	
Lyrics	
LM Top- k  Acc	
LM	
Reconstruction	


 


AP \uparrow 
	
 


AUC \uparrow 
	
 


Acc \uparrow 
	
 


Score \uparrow 
	
 


Top-1 \uparrow 
	
 


Top-5 \uparrow 
	
 


Top-10 \uparrow 
	
 


PPL \downarrow 
	
 


PESQ \uparrow 
	
 


STOI \uparrow 
	
 


Mel  L_{1}\downarrow 
	





LeVo BEST-RQ

(Kmeans)
	
0.345	
0.891	
0.171	
0.499	
–	
–	
–	
–	
–	
–	
–	


MuSeC-S1A16	
0.346	
0.894	
0.365	
0.490	
0.651	
0.905	
0.955	
1.694	
2.201	
0.683	
0.883	


MuSeC-S0A16	
0.292	
0.854	
0.358	
0.443	
0.532	
0.807	
0.882	
5.771	
1.540	
0.616	
1.178	


MuSeC-A16	
0.286	
0.850	
0.360	
0.317	
0.582	
0.811	
0.902	
6.543	
2.246	
0.689	
0.831	










IV Experiments



IV-A Training details



Datasets Training data are drawn from large-scale public music corpora. Stage 1 uses 5,000 hours of music, segmented into  10  s clips, to extract SSL features for  k -means training. Stage 2 uses 120,000 hours of music at  24  kHz, randomly cropped into  6  s segments to train the codec. Stage 3 uses 20,000 hours of high-quality music at  48  kHz. For lyrics transcription evaluation, since the corresponding MARBLE datasets have limited Chinese/English coverage, we additionally construct a small bilingual test set that is held out from the training pool and excluded from codec training.




Training Configuration We use AdamW ( \beta_{1}=0.5 ,  \beta_{2}=0.9 ) to optimize the generator and discriminators, with an initial learning rate of  2\times 10^{-4}  under cosine decay with linear warmup. A weight decay of  5\times 10^{-2}  is applied to the Transformer backbones and disabled for all other parameters. The frozen semantic encoder has 330M parameters and is not updated during training; the trainable acoustic encoder–decoder comprises a 45M ConvNet and a 135M Transformer backbone. Stage 1 fits the  k -means quantizer on CPU for 6 epochs. Stages 2–3 are trained on 8 NVIDIA A100 80GB GPUs with a per-GPU batch size of 2 (total batch size 16); Stage 2 trains for  800 k steps and Stage 3 for  1 M steps.






IV-B Evaluation tasks and metrics



We evaluate MuSeC along three axes, namely content preservation, LM friendliness, and reconstruction quality. Content preservation covers music semantic content (including its linguistic/lyrics component) and music acoustic content.




Content Preservation Following the two-way distinction established in Sec. III-A, we probe how well the tokens preserve music semantic content and music acoustic content. For music semantic content, we evaluate music tagging on MagnaTagATune (MTT), the standard benchmark for high-level music description, together with lyrics transcription for its linguistic component, using a lightweight CTC-based probe on the frozen tokens and reporting a normalized score derived from its CTC loss (higher is better). For music acoustic content, we evaluate chord estimation on GuitarSet, a standard chord benchmark that reflects the local, score-level structure targeted by the acoustic stream. These tasks serve as representative single-task proxies for the broader trends established by the layer-wise probing in Sec. III-A.




LM Friendliness We adopt a multi-token prediction (MTP) setup similar to Marvis-TTS11
              1
              
              
   
  - rev_ev_c50de153ad3341c3b1e345c9 · wrk_97b75cdbbdfb502c77b77893 · parsed_c5c49d78469fbebf41fc44ea [24000, 32000):          https://github.com/Marvis-Labs/marvis-tts: a 500M-parameter autoregressive LM predicts the first codebook, while an MTP module predicts the remaining codebooks conditioned on the LM outputs. We report perplexity (PPL) and Top- k  token accuracy ( k\in\{1,5,10\} ) on the first-codebook predictions.




Reconstruction Quality We report PESQ [32], STOI [33], and the Mel-spectrogram  L_{1}  distance between reference and reconstructed audio. As PESQ and STOI are defined for single-channel speech, we compute them per channel on the left and right channels and average the two, using them as perceptual-quality and intelligibility proxies; the Mel-spectrogram  L_{1}  distance complements them by capturing full-band spectral fidelity that these speech-oriented metrics do not cover.






IV-C Evaluation Results



Table I presents results for the three evaluation axes in Sec. IV-B. We benchmark two MuSeC configurations, each with one semantic codebook and either 8 (reduced) or 16 (full) acoustic codebooks, to enable a more direct comparison with XCodec-YuE and to illustrate acoustic-stream scaling. Overall, MuSeC delivers the best reconstruction quality and the highest Top- k  accuracy while remaining competitive on every content-preservation metric, achieving the strongest overall trade-off among the three axes.




Content preservation The full MuSeC configuration achieves the best overall content preservation, with the strongest results on music semantic content (MTT AUC and lyrics) and music acoustic content (chords). It is essentially on par on MTT AP, where the gap to XCodec-YuE (0.347 vs. 0.346) is within noise. Notably, semantic content (MTT and lyrics) is preserved comparably by both configurations, whereas chord accuracy improves markedly from the reduced to the full setting. This indicates that additional acoustic codebooks mainly benefit music-acoustic structure and leave the semantic content intact; we examine this complementary behavior further in Sec. V.




LM friendliness Both MuSeC configurations substantially improve Top- k  accuracy over XCodec-YuE despite operating at half the frame rate (25 vs. 50 Hz), strengthening the claim that semantic–acoustic factorization yields a more structured token space than simply increasing token density. MuCodec-LeVo attains the lowest first-codebook PPL, but this reflects its single semantic codebook, whose tokens are trivially predictable at the cost of severely degraded reconstruction and content preservation; its Top- k  accuracy remains well below both MuSeC and XCodec-YuE.




Reconstruction quality MuSeC consistently outperforms the baselines in reconstruction quality, with the largest gains in the full setting. Notably, even the reduced setting improves PESQ, STOI, and Mel- L_{1}  distance over XCodec-YuE while operating at half the frame rate, which also halves the sequence length the LM must model. Increasing the acoustic codebooks from 8 to 16 further improves perceptual quality and intelligibility, demonstrating that the acoustic stream scales reconstruction fidelity while preserving the semantic benefits of the codec design.



 Refer to caption 
Fig. 3: MIR task performance for four settings: the continuous LeVo BEST-RQ representation (semantic topline), its  k -means quantized form (semantic tokens only), the full MuSeC (S1A16), and the acoustic-only variant (A16). Evaluation follows Sec. III-A.






V Ablations



Table II highlights the role of the semantic codebook and its interaction with the acoustic stream. Disabling semantic tokens (S0A16) consistently degrades content preservation, LM friendliness, and reconstruction quality, indicating that the semantic codebook serves as a crucial backbone for both waveform reconstruction and autoregressive modeling. In contrast, removing the semantic branch (A16) yields the best reconstruction scores but substantially harms LM friendliness, suggesting that a purely acoustic RVQ representation can be optimized for fidelity while producing less predictable tokens. Notably, the full model (S1A16) closely matches the semantic reference (LeVo BEST-RQ after quantization) for both music semantic content (MTT) and lyrics, showing that semantic constraints are effectively preserved during quantization and reconstruction.




Compared with the original continuous LeVo BEST-RQ representation (Fig. 1, layer 6), the  k -means quantized semantic tokens alone lose substantial acoustic information: chord accuracy drops from  0.542  to  0.171 , while music semantic content is largely retained. Interestingly, this missing acoustic content is largely recovered once the acoustic codebooks are introduced: chord accuracy rises back to  0.365  in the full MuSeC (S1A16), at almost no cost to semantic content (e.g., MTT AUC  0.891\!\to\!0.894 , lyrics  0.499\!\to\!0.490 ). We further investigate this complementary behavior across all MIR tasks. As shown in Fig. 3, the two streams exhibit a clean double dissociation: adding the acoustic stream restores acoustic content (chord, key, beat) while leaving semantic scores intact, whereas adding the semantic stream restores semantic content while barely moving the acoustic scores, with lyrics improving from  0.317  to  0.490  and emotion (R2V) from  0.07  to  0.37 . Notably, S1A16 and A16 reach almost identical chord accuracy ( 0.365  vs.  0.360 ), confirming that the chord content in the full model is supplied almost entirely by the acoustic stream. Although it still trails the continuous topline ( 0.542 ), the acoustic stream already recovers much of the acoustic content lost to the  k -means discretization of the semantic tokens ( 0.171 ).




This complementary behavior, in which each stream recovers only its own content type without disturbing the other, provides direct evidence that our task-grounded definitions of music semantic content and music acoustic content capture distinct factors, and that MuSeC’s two-stream design effectively separates them.






VI Conclusion



In this study, we propose MuSeC, a reconstruction-oriented codec for high-fidelity LLM music generation. MuSeC uses a task-grounded definition of music semantics, obtained by evaluating SSL representations on MARBLE MIR tasks. It adopts a music-specific SSL backbone to provide semantic tokens. With a semantic-acoustic decoupled design operating on mixed music, MuSeC preserves high-level musical attributes and singing semantics, complemented by an acoustic RVQ stream for faithful waveform reconstruction. Our experiments demonstrate that MuSeC achieves stronger content preservation and higher reconstruction quality than existing tokenizers, and produces discrete units more amenable to autoregressive language modeling.






References



      
[1]
 X. Zhang, D. Zhang, S. Li, Y. Zhou, and X. Qiu, “Speechtokenizer: Unified speech tokenizer for speech large language models,” arXiv preprint arXiv:2308.16692, 2023.



      
[2]
 D. Yang et al., “Uniaudio: An audio foundation model toward universal audio generation,” arXiv preprint arXiv:2310.00704, 2023.



      
[3]
 A. Défossez, J. Copet, G. Synnaeve, and Y. Adi, “High fidelity neural audio compression,” arXiv preprint arXiv:2210.13438, 2022.



      
[4]
 R. Kumar, P. Seetharaman, A. Luebs, I. Kumar, and K. Kumar, “High-fidelity audio compression with improved rvqgan,” in Proc. NIPS, 2023.



      
[5]
 N. Zeghidour, A. Luebs, A. Omran, J. Skoglund, and M. Tagliasacchi, “Soundstream: An end-to-end neural audio codec,” IEEE/ACM Transactions on Audio, Speech, and Language Processing, vol. 30, pp. 495–507, 2021.



      
[6]
 R. Deng, Y. Gong, Q. Gao, L. Jin, Q. Cheng, Z. Fei, S. Li, and X. Qiu, “CodecBench: A Comprehensive Benchmark for Acoustic and Semantic Evaluation,” arXiv preprint arXiv:2508.20660, 2025.



      
[7]
 L. Wang, H. Chen, S. Wu, Z. Wu, H. Zhou, C. Zhang, T. Wang, and H. Zhang, “AudioCodecBench: A Comprehensive Benchmark for Audio Codec Evaluation,” arXiv preprint arXiv:25

### NP-2 · 比较证据不足，尚不能作出新颖性判断

提出基于音乐相似度统计分析重复结构并确定结构相关小节的方法，将统计得到的结构相关小节用于FC-Attention的细粒度关注范围。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有两篇参考文献均为相似度矩阵用于音乐结构分析提供了部分依据，但单卡判断未确认其专门以相似度统计探究重复结构；更未确认依据统计结果定位结构相关小节，并将这些小节直接设为细粒度注意力对象。两篇文献分别涉及的相似度建模与结构分析不能据此推定目标主张的完整机制已被单篇披露，也不能将材料未提及视为已证实差异。因此，关键特征及其组合仍无法裁定。  
**置信度：** 0.94  
**报告摘要：** 已有音乐结构分析研究利用片段间相似度构造自相似矩阵，并将其用于特征学习或边界检测；例如《Self-Similarity-Based and Novelty-based loss for music structure analysis》还以新颖度分数定位片段边界，SSM-Net则以标注结构关系监督自相似矩阵学习。这些工作与本查新点在相似性信息和音乐结构分析方面有所交集，但现有证据未确认其专门据相似度统计识别重复结构、据此确定结构相关小节，并将这些小节直接设为细粒度注意力对象的完整机制。因此目前尚不能作出新颖性裁定。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_40ef221ac0c08df93ce1d524：已读摘要及方法正文说明，该文以音频时间片段的成对相似度构造自相似矩阵，并以标注片段标签形成的矩阵监督学习；再从矩阵估计新颖度分数以检测片段边界。正文也说明自注意力用于让特征表示依赖曲目上下文。材料可支持对相似度矩阵、重复假设及边界检测机制作有限比较，但未确认其专门以相似度统计分析重复结构，也未见据此定位小节并将这些小节作为细粒度注意力对象的机制；本判断仅限已读部分。
F1：正文明确以成对时间片段的相似度构造自相似矩阵，并用标注片段标签生成的矩阵监督学习；引言也将重复列为音乐结构分析的常见假设。这确认了相似度矩阵与结构/重复相关分析的一部分机制，但已读内容将其用于矩阵学习和新颖度边界检测，未确认相似度统计专门用于探究重复结构。
F2：已读正文描述自相似矩阵经卷积得到新颖度分数并用于片段边界检测；自注意力则使特征表示依赖曲目上下文。材料未说明依据相似度统计确定结构相关小节，也未说明注意力直接以这些小节作为细粒度关注对象，因此不足以判断该特征。 (cards: card_3aa3b7796e59704f1e9c87e7)
  - wrk_cce8f9e40216e66f5f8ac772：已读摘要及方法正文确认，SSM-Net以编码器生成的嵌入对之间的余弦相似度构造自相似矩阵，并以标注片段标签生成的真实矩阵作为训练目标；这为相似性建模及音乐结构分析提供了有限比较依据。但已读材料未确认其将相似度统计用于分析重复结构，也未确认据此定位结构相关小节或将这些小节直接作为细粒度注意力对象。
F1：原文说明以嵌入对的余弦相似度构造估计自相似矩阵，并以同属标注片段的时间位置具有相同标签关系构造真实矩阵，确认了相似度矩阵与音乐结构标签分析的部分机制；但未确认其专门以相似度统计探究重复结构，因此该必要用途仍未知。
F2：已读方法正文描述的是通过相似度构造自相似矩阵并以结构标签矩阵训练编码器；未说明由统计结果确定结构相关小节，也未说明注意力直接以这些小节为细粒度关注对象，故该组合机制无法判断。 (cards: card_42f45ee87a21c9ba87301e88)

**原文核验证据：**
  - rev_ev_6e7eba59a3634a8ca22b9e32 · wrk_40ef221ac0c08df93ce1d524 · parsed_0c0ac493d6f3d689770f1cb7 [0, 8000): 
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
  - rev_ev_c7b7326eb506897ad09eec6b · wrk_40ef221ac0c08df93ce1d524 · parsed_0c0ac493d6f3d689770f1cb7 [8000, 16000):  or [24] in the case of a (time,time) SSM, which is our case).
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
  - rev_ev_a8e695193cb4b1f612c149ac · wrk_40ef221ac0c08df93ce1d524 · parsed_0c0ac493d6f3d689770f1cb7 [16000, 24000): {S}}_{ij}^{\theta} .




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
  - rev_ev_02a7d25feac78dca2fdcafac · wrk_cce8f9e40216e66f5f8ac772 · parsed_53355b1b42fcca921adec00a [0, 8000): 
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

### NP-3 · 比较证据不足，尚不能作出新颖性判断

针对音乐token序列的时序表达，采用小节和节拍信息构建位置表示，并与token embedding拼接后经线性层映射，作为每个token的最终表示。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片中，部分文献明确采用小节或其他音乐结构信息表达时序/位置，另有文献以结构标签替代通常的序列位置索引；但这些判断均未确认目标所要求的小节与节拍信息组合。关于分别构造小节、节拍嵌入，与 token 嵌入拼接并经线性层映射的关键流程，各卡片均为 unknown，不能据此认定为已证实差异或相同。现有材料也未显示任何一篇参考文献披露目标主张的完整特征组合；由于关键融合机制尚未核实，无法据此作出新颖性裁定。  
**置信度：** 0.94  
**报告摘要：** 已有研究以音乐结构信息表达时序或位置：StructurePE与F-StrIPE将结构标签用于位置编码，SymphonyNet以小节顺序和音符位置构造三维位置嵌入，另有工作以小节内起音位置等信息表示乐谱时间。这些方法与本查新点在利用音乐度量或结构信息方面相关，但其信息来源、嵌入组织方式各异；现有材料未能确认目标所述的小节与节拍表示分别构造后，与token embedding拼接并经线性层映射为最终表示的完整流程。故目前尚不能据此判断该具体方案的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_3e283f68e86d1772e5a9fd98：已读摘要及正文片段显示，该文将复调音乐转为按时间及同起音时音高排序的单变量序列，并以起音、结束时间、时间间隔等变量表示节奏；其模型以给定节奏结构为条件，支持非均匀、复杂节奏。已读材料未确认以小节和节拍信息取代序列绝对位置，也未显示分别构造小节、节拍嵌入并与token嵌入拼接后线性映射的机制。
F1：正文说明该方法按时间顺序处理音符，并以起音、结束时间、时间间隔及曲中时间表示节奏，且可处理任意固定节奏结构；但未确认其以小节和节拍信息作为位置表示并取代token序列绝对位置，故不足以判断该特征。
F2：已读正文描述的是LSTM输入中的音符及节奏变量，并提及将原始输入线性映射至较高维表示；但未确认分别获得小节、节拍嵌入，也未确认与token嵌入拼接后经线性层形成最终表示，故不足以判断该特征。 (cards: card_28b108687a099190f7a11788)
  - wrk_d3a2e4406ecc1c32ee34c3dc：已读材料可用于有限比较：该文将乐谱起音表示为相对当前小节起点的位置，并以小节长度辅助重建绝对音乐时间；同时说明其模型对各属性token流分别嵌入，再求和并经LayerNorm形成共享嵌入。材料未说明节拍embedding与token embedding拼接后经线性层映射的机制；其小节相关信息属于输出token化方案，不能据此确认目标特征所述的完整位置表示结构。
F1：原文明确以小节内相对起点的位置及前一小节长度两个token重建绝对音乐时间，确认了小节信息参与时序表达；但未确认节拍信息也用于该位置表示，且这是输出token化而非已说明的完整位置编码机制。
F2：原文说明各属性token流分别映射到嵌入空间后求和并经LayerNorm形成共享嵌入，但未说明分别形成小节和节拍embedding，也未说明与token embedding拼接后经线性层映射；因此该特征的关键机制无法确认。 (cards: card_1121336f3de069a8fbefd917)
  - wrk_7263dbdd6f6f747b6b74da34：已读摘要及正文片段可确认该文研究从节拍量化的符号乐谱预测层级节拍结构，并具体描述了以钢琴卷帘和起音卷帘为输入的TCN、按下拍位置预测层级标签，以及CRF解码机制。这些材料可用于有限比较其节拍结构建模方式；但未见以小节和节拍embedding与token embedding拼接、再经线性层形成token表示的机制。
F1：正文说明模型以16分音符量化的钢琴卷帘和起音卷帘为输入，并在对应下拍的时间步预测层级节拍标签；这确认其利用音乐节拍结构进行预测，但未确认以小节和节拍信息构造每个token的时序位置表示，也未说明其取代token绝对序列位置。
F2：已读方法描述的是TCN特征、线性层输出节拍层级预测及CRF解码；没有说明分别形成小节embedding和节拍embedding，也没有披露它们与token embedding拼接后经线性映射形成最终token表示，故该特征关系无法判断。 (cards: card_3a878b50096960dfa0f45299)
  - wrk_9312226b4682a3e5e839f473：已读材料包括摘要及论文方法、实验和结论部分，可用于比较其音乐结构位置编码的结构信息来源及注入方式。正文说明每个时间步的结构向量由 tempo、section、chord、melody 等标签构成；绝对变体将结构索引嵌入后加到输入，相对变体则将结构索引差异嵌入注意力矩阵。材料未确认以小节和节拍作为该方法的位置依据，也未显示小节、节拍表示与token表示拼接后经线性层映射的机制；其中提及的 bar/position 属于对 PopMAG 的背景介绍，不能据此归为本文方法。
F1：本文方法为每个时间步构造由 tempo、section、chord、melody 等结构标签组成的位置向量，并据此进行绝对或相对位置编码；已读内容未确认其以小节和节拍信息作为位置依据，也未确认排除token绝对位置的必要条件，因此不足以判断该特征。
F2：本文绝对变体将结构索引嵌入后加到输入，相对变体将结构索引差异嵌入注意力矩阵；已读方法描述未确认分别形成小节与节拍embedding、与token embedding拼接并经线性层映射，故不足以判断该组合机制。 (cards: card_9a20eb209240d2eb98aa5683)
  - wrk_9976a3fa9af0985a71cfbdec：已读材料包括摘要、相关工作及方法部分，足以有限比较该文的音乐时序结构表示：文中以小节标记和小节内位置标记组织事件，并在三维位置嵌入中编码小节顺序、音符位置及轨道属性；同时明确称将构造的嵌入相加作为模型输入。材料未确认其分别形成小节与节拍 embedding，也未描述与 token embedding 拼接后经线性层映射的机制；因此对该具体融合流程不能作肯定或否定判断。
F1：该文以小节起止标记及小节内位置标记表示音乐事件的时间位置，并在三维位置嵌入中编码小节顺序和音符位置，确认了基于音乐结构而非单纯序列绝对位置的时序表示部分；但已读内容未确认其节拍信息如何构成位置表示，也未充分说明该表示完全取代序列绝对位置。
F2：已读方法部分说明该文构造三维位置嵌入并将构造的嵌入相加作为模型输入，但未说明分别获得小节与节拍 embedding，也未确认其与 token embedding 拼接后经线性层映射；现有材料不足以判断这一具体融合机制。 (cards: card_caddd8ed9773f89a467402f6)
  - wrk_1135cc6a4dd139fa2320d4e3：已读材料可用于有限比较：该文献明确讨论以时间索引或多分辨率结构标签构造位置编码，并在音乐生成任务中评估结构信息；其中 F-StrIPE 将通常的时间索引替换为结构标签向量，但已读内容未确认这些标签具体是小节与节拍，也未披露分别形成小节、节拍 embedding 后与 token embedding 拼接并经线性层映射的输入表示流程。
F1：原文明确说明 F-StrIPE 可用多分辨率结构标签向量替代通常取值为时间索引的序列位置，因此确认了以结构信息而非普通时间索引编码位置这一部分机制；但已读材料未确认标签具体包含小节和节拍，也未说明其是否取代 token 的绝对序列位置，故必要条件仍不完整。
F2：已读方法段描述的是将结构标签用于位置编码及其在注意力中的作用，实验段提及 chord 注释等结构信息；这些内容不足以确认分别获得小节、节拍 embedding，并与 token embedding 拼接后经线性层形成最终表示，具体融合与映射机制未知。 (cards: card_ed46871b46293acc16be8891)
  - wrk_8387836f5bcb5760dc0f80fb：已读摘要及正文片段确认，F-StrIPE 将结构标签作为位置索引输入位置编码，并可使用多个结构层级；实验中包含 phrase（measure）层级。材料未确认其使用小节与节拍两类信息，也未披露分别形成小节、节拍 embedding 后与 token embedding 拼接并经线性层映射的流程。
F1：正文说明结构位置索引可由每个时间步的结构标签构成向量，并以结构标签替代标准位置编码中的线性序列索引；实验还使用 measure 级 phrase 标签。这确认了以音乐结构信息构造位置表示的一部分机制，但未确认其具体采用小节和节拍信息，也未确认二者取代绝对位置的组合方式。
F2：已读正文描述的是结构标签经随机傅里叶或随机特征构造位置编码，并在注意力计算中结合内容信息；没有说明分别生成小节、节拍 embedding，再与 token embedding 拼接并经线性层映射。因此该具体融合机制无法判断。 (cards: card_11e4906a66ca9b987b8f823c)

**原文核验证据：**
  - rev_ev_3eab2a30f1a97d06b9eeb76a · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [0, 8000): 
Modelling Symbolic Music: Beyond the Piano Roll



Christian Walder

Affiliation: CSIRO Data61

Affiliation: 7 London Circuit, Canberra, 2604, Australia.

Email: christian.walder@data61.csiro.au



Abstract

    
In this paper, we consider the problem of probabilistically modelling symbolic music data. We introduce a representation which reduces polyphonic music to a univariate categorical sequence. In this way, we are able to apply state of the art natural language processing techniques, namely the long short-term memory sequence model. The representation we employ permits arbitrary rhythmic structure, which we assume to be given. We show that our model is effective on four out of four piano roll based benchmark datasets. We further improve our model by augmenting our training data set with transpositions of the original pieces through all musical keys, thereby convincingly advancing the state of the art on these benchmark problems. We also fit models to music which is unconstrained in its rhythmic structure, discuss the properties of this model, and provide musical samples which are more sophisticated than previously possible with this class of recurrent neural network sequence models. We also provide our newly preprocessed data set of non piano-roll music data.

  



1 Introduction



Algorithmic music composition is an interesting and challenging problem which has inspired a wide variety of investigations [1]. A number of factors make this problem challenging. From a neuroscience perspective, there is a growing body of evidence which links the way we perceive music and the way we perceive natural language [2]. As such, we are highly sensitive to subtleties and irregularities in either of these sequential data streams.




The intensity of natural language processing (NLP) research has surged along with the availability of datasets derived from the internet. Within the field of NLP, the broad range of techniques collectively known as deep learning have proven dominant in a number of sub-domains — see e.g. [3]. Much of this research may find analogy in music, including algorithmic composition. Indeed, the very problem of data driven natural language generation is currently the subject of vigorous investigation by NLP researchers [4, 5].




Nonetheless, algorithmic composition presents unique technical challenges. In contrast to the words that make up text data, musical notes may occur contemporaneously. In this way, viewed as a sequence modelling problem, music data is multivariate. Moreover, the distribution of valid combinations of notes is highly multi-modal — while a number of musical chords may be plausible in a given context, arbitrary combinations of the notes which make up those chords may be rather implausible.




The outline of the paper is as follows. In section 2 we begin by providing an overview of the relevant work in NLP and algorithmic composition. Section 3 introduces the key elements of our approach: Long Short-Term Memory (LSTM) sequence modelling, our reduction to univariate prediction, our data representation, and our data augmentation scheme. In section 4 we present our experimental results, before summing up and suggesting some possible directions for future work in the final section 5.






2 Related Work



2.1 Natural Language Processing



Early NLP work focused on intuitively plausible models such as Chomsky’s (arguably Anglo-centric) context free grammars, and their probabilistic generalizations. More recently however, less intuitive schemes such as n-gram models have proven more reliable for many real world problems [6]. In just the last few years, an arguably even more opaque and data driven set of techniques collectively known as deep learning have been declared the new state of the art on a range of tasks [3]. A key building block is the so called recurrent neural network (RNN), the example of which we are most concerned with is the LSTM of Hochreiter and Schmidhuber [7]. Like all RNNs, the LSTM naturally models sequential data by receiving as one of its inputs its own output from the previous time step. As clearly articulated in the original work [7], the LSTM is especially designed to overcome certain technical difficulties which would otherwise prevent the capturing of long range dependencies in sequential data. Nonetheless, the power of the model has been largely dormant until the ready availability of massively parallel computing architectures in the form of relatively inexpensive graphics processing units (GPUs).
In a basic LSTM language model, the output  \bm{o}_{t}  of the LSTM at time  t  is used to predict the next word  \bm{x}_{t+1} , while the unobserved state  \bm{s}_{t}  stores contextual information. The  \bm{x}_{t}  typically encode words as one hot vectors with dimension equal to the size of the lexicon and a single non-zero element equal to one at the index of the word. Before inputting to the LSTM cell, the  \bm{x}_{t}  are transformed linearly by multiplication with an embedding matrix, which captures word level semantics. This embedding may be learned in the context of the language model, or pre-trained using a dedicated algorithm such as [8].






2.2 Algorithmic Composition



Polyphonic music modelling may be viewed as a sequence modelling problem, in which the elements of the sequence are, for example, those sets of notes which are sounding at a particular instant in time. Sequence modelling has a long history in machine learning, and a large body of literature exists which studies such classic approaches as the hidden Markov model (HMM) [9]. Recently, more general RNN models have been shown to model musical sequences more effectively in practice [1].




RNNs have long been applied to music composition. The CONCERT model of Mozer [11] models a melody line along with its rhythmic structure, as well as an accompanying chord sequence. CONCERT uses the five dimensional pitch representation of Shephard [12] in order to capture a notion of perceptual distance. Another interesting feature of CONCERT is the treatment of rhythmic information, in which note durations are explicitly modeled. Aside from CONCERT, the majority of models employ a simple uniform time discretization, which severely limits the applicability of the models to realistic settings.




Allan and Williams used an HMM with hidden state fixed to a given harmonic sequence [3], and learned transition probabilities (between chords) and emission probabilities (governing note level realizations).




The suitability of the LSTM for algorithmic composition was noted in the original work [7], and later investigated by Eck and Schmidhuber for the blues genre [14], although the data set and model parameter space were both small in the context of current GPU hardware.




Finally, we note that other ideas specifically from NLP have also been used for modelling music, including hierarchical grammars [15, 16].








3 Our Approach



3.1 LSTM Language Model Architecture



We wish to leverage insights from state of the art language models, so we take a particular multi-layer LSTM as our starting point [17]. This model broadly fits our general description of the LSTM based language model in subsection 2.1, with several non-trivial computational refinements such as an appropriate application of dropout based regularization [18]. We will show that the model of [17] is effective in our context as well, by reducing the music modelling problem to a suitable form.






3.2 Reduction to Univariate Prediction






(a) 








midi 63	
0	
0	
0	
0	
0	
0	
1	
1	
1	
0	


midi 62	
0	
0	
1	
1	
0	
0	
0	
0	
0	
0	


midi 60	
0	
0	
0	
0	
0	
1	
1	
1	
1	
0	


midi 58	
0	
1	
1	
1	
0	
0	
0	
0	
0	
0	


midi 55	
0	
0	
0	
1	
1	
1	
1	
0	
1	
0	


 t 	
0	
0	
0	
0.5	
1	
1	
1	
1.5	
1.5	
2	


 \Delta t_{\text{event}} 	
1	
1	
1	
0	
1	
1	
0	
0.5	
0	
0	


 \Delta t_{\text{step}} 	
0	
0	
0.5	
0.5	
0	
0	
0.5	
0	
0.5	
0	


 \epsilon_{\text{onset}} 	
0	
1	
0	
0	
0	
1	
0	
  - rev_ev_2fc3cc005c26a7177590ab14 · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [8000, 16000): 
0	
0	
0	


 \epsilon_{\text{offset}} 	
0	
0	
0	
0	
1	
0	
0	
1	
0	
1	


target	
70	
74	
67	
-	
72	
75	
-	
67	
-	
-	


lower bound	
0	
70	
0	
-	
0	
72	
-	
0	
-	
-	





(b) 



Figure 1: The first bar of Tchaikovsky’s Song of the Lark — see section 3.3 for a description.




It is possible, as in the RNN-Restricted Boltzmann Machine (RNN-RBM) of [1], to modify the output or prediction layer of the basic RNN language model architecture, such that it supports multivariate prediction. As we shall see, our reduction to a simple univariate problem is at least as effective in practice. Moreover, by reducing the problem in this way, we can easily leverage future advances in the highly active research area of NLP.




The reduction is motivated by the problem of modelling a density over multisets  \bm{c}\in\mathcal{C}  with underlying set of elements  \mathcal{X}=\left\{1,2,\ldots,d\right\} . For our purposes,  \mathcal{X}  represents the set of  d  musical notes (or piano keys, say), and  \bm{c}  is an unordered set of (possibly repeated) notes in a chord. Since  \mathcal{X}  contains ordinal elements, we can define a bijective function  f:\mathcal{C}\rightarrow\mathcal{O} , where  \mathcal{O}  is the set of ordered tuples with underlying set of elements  \mathcal{X} . Now, for  \bm{o}\in\mathcal{O}  such that  \bm{o}=\left(o_{1}\leq o_{2}\leq\ldots,o_{|\bm{o}|}\right) , we can always write




	
 p(\bm{o})=\prod_{i=1}^{|\bm{o}|}p(o_{i}|o_{1},o_{2},\ldots,o_{i-1}). 	
	
(1)	


Hence, we can learn (or infer)  p(\bm{c})  by solving a sequence of univariate learning problems. If the cardinality  |\bm{o}|  is unknown, we simply model an “end” symbol, which we may denote by  d+1 .




This is similar in spirit to the fully visible sigmoid belief network (FVSBN) [19], which is in turn closely related to the neural autoregressive distribution estimator (NADE) [20]. Both the FVSBN and NADE have been combined with RNNs and applied to algorithmic composition, in [21] and [1], respectively. These methods employ a similar factorization to (1), but apply it to a binary indicator vector of dimension  d , which has ones in those positions for which the musical note is sounding. Our approach is well suited to sparse problems (those in which  |\bm{o}|\ll d ), and also to unrolling in time in order to reduce the polyphonic music problem to a sequence of univariate prediction problems, as we explain in the next section. Indeed, to apply the unrolling in time idea of the next sub-section to an FVSBN type setup would require unrolling  d  steps per chord, whereas as we shall see our approach need only unroll as many steps as there are notes in a given chord.






3.3 Data Representation



Following from the previous section, our idea is essentially to model each note in a piece of music sequentially given the previous notes, ordered first temporally and then, for notes struck at the same time, in ascending order of pitch. Similarly to the previous subsection, this defines a valid probability distribution which — in contrast to the RNN-RBM but similarly to the RNN-NADE [1] --- is tractable by construction.11
              1
              
              
              
            For example, there no known tractable means of computing the exact normalization constant of an RBM, as is required for computing say the test set likelihoods we report in section 4.




To achieve this, we employ the data representation of Figure 1. In this work, we assume the rhythmic structure, that is the note onset and offset times, is fixed. While we could model this as well, such a task is non-trivial and beyond the scope of this work.




In Figure 1, the musical fragment is unrolled into an input matrix (first ten rows), a target row, and a lower bound row. At each time step, the LSTM is presented with a column of the input, and should predict the value in the target row, which is the midi number of the next note to be “turned on”. The lower bound is due to the ordering by pitch — notes with simultaneous onsets are ordered such that we can bound the value we are predicting, so we must incorporate this into the training loss function.




Roughly speaking, the “midi” rows of the input indicate which notes are on at a given time. We can only allow one note to turn on at a time in the input, since we predict one note at a time, hence the second column has only pitch 70 turned on, and the algorithm should ideally predict that the next pitch is 74 (given a lower bound of 70), even though musically these notes occur simultaneously. Conversely, we can and do allow multiple pitches to turn off simultaneously (as in columns 5 and 10), since we are not predicting these — the notes to turn off are dictated by the rhythmic structure (algorithmically, this requires some simple book keeping to keep track of which note(s) to turn off).




The non-midi input rows 6 to 10 represent the rhythmic structure in a way which we intend to aid in the prediction.  \Delta t_{\textit{event}}  is the duration of the note being predicted,  \Delta t_{\textit{step}}  is the time since the previous input column,  \epsilon_{\text{onset}}  is 1 if and only if we are predicting at the same time as in the previous column,  \epsilon_{\text{offset}}  is 1 if and only if we are turning notes off at the same time as in the previous column, and  t  represents the time in the piece corresponding to the current column (in practice we scale this value to range from 0 to 1). In the figure, the time columns are all in units of quarter notes.




This representation allows arbitrary timing information, and is not restricted to a uniform discretization of time as in many other works, e.g. [1, 3]. A major problem with the uniform discretization approach is that in order to represent even moderately complex music, the grid would need to be prohibitively fine grained, making learning difficult. Moreover, unlike the “piano roll” approaches we explicitly represent onsets and offsets, and are able to discriminate between, say, two eighth notes of the same pitch following one another as opposed to a single quarter note.






3.4 Data Augmentation



Data augmentation provides a simple way of encoding domain specific prior knowledge in any machine learning algorithm. For example, the performance of a generic kernel based classifier was advanced to the then state of the art in digit recognition by augmenting the training dataset with translations (in the image plane, for example by shifting all images by one pixel to the right), yielding the so-called virtual support vector machine algorithm [22]. There, the idea is that if the transformation leaves the class label unchanged, then the predictive power can be improved by having additional (albeit dependent) data for training. It can also be rather effective to encode such prior knowledge directly in the model, however this is typically more challenging in practice [23], and beyond the scope of the present work.




Here we transpose our training data through all 12 (major or minor) keys, by transposing each piece by  n  semi-tones, for  n=-6,-5,\ldots,4,5 . To the best of our knowledge this method has not been used in this context, with many authors instead transposing all pieces to some target key(s), such as C/A minor as in [3] or C/C minor as in [1]. Although simple and widely applicable to all approaches, we will see that augmenting in this way will lead to a uniformly substantial improvement in predictive power on all the datasets we consider. Moreover, by augmenting we can avoid the non-trivial sub-problem of key identification, which is arguably not even relevant for pieces that modulate.








4 Experiments



In this section, we first provide an overview of our experimental setup, before proceeding to demonstrate the efficacy of our approach. We proceed with the latter in two steps. First, in subsection 4.2 we verify the effectiveness of our model and data representation by comparing wit
  - rev_ev_3f471ea283b3a60e2c8e0bf2 · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [16000, 24000): h previous approaches to the modelling of piano roll data.
Then, in subsection 4.3 we demonstrate our model on the new task of modelling non piano-roll data.




4.1 Implementation Details and Experimental Setup



After representing the data in the form depicted in Figure 1, our algorithmic setup is similar to [17], with two minor differences. The first is that some of the data columns do not have prediction targets (those with a dash in the target row of Figure 1). Here, we apply the usual LSTM recurrence but without any loss function contribution (in training) or output sampling (when generating samples from the trained model). The second difference is that the target value is lower bounded by a known value in some cases as described in subsection 3.3. The correct way to implement this is trivial: only those output layer logits whose indices satisfy the bound are considered at the output layer.
In line with the parameter naming conventions in [17], we used two LSTM layers, an 800 dimensional linear embedding, a dropout “keep” fraction of 0.45, mini batches of size 50, and we limited the unrolling of the recurrence relation to 150 steps for computational reasons. We used the Adam optimizer with the recommended default parameters [24]. We optimized for up to 60 epochs, but terminated early if the validation likelihood did not improve (vs. the best so far) while the training likelihood did improve (vs. the best so far) four times in a row, at which point we kept the model with best validation score. This typically took 10 to 20 epochs in total, requiring up to around two days training for our largest problem. After training however, it only took around a second to sample an entire new piece of music, even with highly unoptimized code. Our implementation used Google’s tensorflow deep learning library,22
              2
              
              
              
            attr /Border [0 0 0]
/C [0 0 0]
/H/I/Subtype/Link
/A ¡¡ /S/URI /URI (https://www.tensorflow.org) ¿¿
user www.tensorflow.org and we did most of the work on an NVIDIA Tesla K40 GPU.






4.2 Benchmark Tests



Table 1: 

Mean test set log-likelihoods per time step, for the piano roll problems introduced in [1].




 Model	
Reference	
Piano.	
Nott.	
Muse.	
JSB.	
	


 DBN-LSTM5	
[25]	
-4.63	
-1.32	
-3.91	
-3.47	
	


HMM (with chord annotations)	
[3]	
—	
—	
—	
-9.24	
	


TSBN	
[21]	
-7.98	
-3.67	
-6.81	
-7.48	
	


RNN-NADE	
[1]	
-7.05	
-2.31	
-5.60	
-5.56	
	


LSTM	
ours	
-6.67	
-2.06	
-5.16	
-5.01	
	


LSTM (augmented)	
ours	
-5.43	
-1.66	
-4.46	
-4.34	
	


LSTM (augmented + pooled)	
ours	
-4.94	
-1.57	
-4.41	
-4.45	
	





Table 2: 

Average test set log-likelihoods per time step for the piano roll problems introduced in [1].




	
Test	


	
Piano.	
Nott.	
Muse.	
JSB	






Train
	
Piano.	
-5.43	
-3.26	
-5.90	
-7.76	


Nott.	
-15.28	
-1.66	
-17.12	
-18.40	


Muse.	
-5.47	
-3.00	
-4.46	
-6.49	


JSB	
-13.83	
-10.03	
-16.16	
-4.34	





Our first test setup is identical to [1]. In line with that work we report log likelihoods rather than the perplexity measure which is more typical in NLP. Four datasets are considered, all of which are derived from midi files:

Piano-midi.de is a collection of relatively complex classical pieces transcribed for piano [2].

Nottingham is a collection of folk tunes with simple melodies and block chords.33
              3
              
              
              
            attr /Border [0 0 0]
/C [0 0 0]
/H/I/Subtype/Link
/A ¡¡ /S/URI /URI (http://tinyurl.com/z2uofrp) ¿¿
user ifdo.ca/~seymour/nottingham/nottingham.html
 

MuseData is a collection of high quality orchestral and piano pieces from CCARH.44
              4
              
              
              
            attr /Border [0 0 0]
/C [0 0 0]
/H/I/Subtype/Link
/A ¡¡ /S/URI /URI (http://www.musedata.org) ¿¿
user www.musedata.org

J. S. Bach is a corpus of chorales harmonized by J.S. Bach, with splits taken from [3].




To compare with previous results [1, 21] we used the pre-processed data provided in piano roll format, which is a sequence of sets of notes lying on a uniform temporal grid with a spacing of an eighth note, and pre-defined train/test/validation splits. To adapt our more general model to this problem, we added an “end” symbol along with each set of notes, as per subsection 3.2. We also omitted the  t  row of Figure 1, which contains a form of “forward information”. In this way, our model solved precisely the same modelling problem as [1], and our likelihoods are directly comparable.




The results in Table 1 include the best model from [1], as well as that of [21]. The LSTM row corresponds to our basic model, which performs encouragingly, outperforming the previous methods on all four datasets. The LSTM (augmented) row uses the data augmentation procedure of subsection 3.4, which proves effective by outperforming the basic model (and all previous approaches) convincingly, on all datasets. The only exception is the DBN-LSTM model55
              5
              
              
              
            However, while not stated in [25], the DBN-LSTM likelihoods are well known merely to be optimistic bounds on the true values. Finally, in addition to the augmentation, we pooled the data from (the training and validation splits of) all four datasets, and tested on each dataset, in order to get an idea of how well the model can generalize across the different data sets. The difference here is minor in all cases but piano-midi.de, where we see further improvement, which is interesting given that piano-midi.de appears to be the most complex dataset overall. There is a small deterioration of this LSTM (augmented + pooled) model performance on the J.S. Bach test set, however Table 2, which is a cross table of performance for training on one dataset and testing on another, shows that this is not the complete picture. Indeed, models trained and tested on different datasets unsurprisingly do far worse than our pooled data model. This suggests that our model with pooling and augmentation as the best overall for algorithmic composition.






4.3 A New Benchmark Problem



Table 3: 

Mean test set log-likelihoods per note for the midi data of [1].




 Model	
Piano.	
Nott.	
Muse.	
JSB.	


 LSTM	
-2.99	
-1.18	
-1.71	
-1.32	




LSTM (augmented)	
-2.28	
-0.99	
-1.33	
-1.07	


LSTM (augmented + pooled)	
-2.14	
-0.99	
-1.34	
-1.25	





In the previous section, we adapted our model to handle the case where time is uniformly discretised, but the number of notes sounding at each time step is unknown. In this section, we use the original midi file data to construct a different, arguably more musically relevant problem. The data, which we have preprocessed as described in the supplementary material, and made available online6 is now in the form of sets of tuples indicating the onset time, offset time, midi note number, and part number (i.e. midi track number) of each event in the original midi file. We model the midi note names conditional on the rhythmic structure (onset and offset times). We also ignore the part numbers, although future work should utilize these, given that individual parts in a piece of music should ideally have a coherence of their own.




Before modelling the above data, we applied a simple preprocessing step in order to clean the timing information. This step was necessary due to the imprecise timing information in some of the source midi files, and would have no effect on “clean” midi data derived from musical scores. In particular, we quantized the onset and offset times to the nearest 96th of a quarter note, unless this would collapse a note to zero duration in which case we left the onset and offset times unchanged. This was especially helpful for the case of the piano-midi.de data, where the onset and offset times often occur extremely close to one another. There are two distinct reasons why we apply this pre-processing step:


1. 

By quantizing the offset ti
  - rev_ev_dec48efa89790091172924d2 · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [24000, 32000): mes, we reduce the number of columns in our data representation, since more notes can “turn off” simultaneously in a single input column. See Figure 1 and the corresponding description of the data representation in subsection 3.3. This in turn effectively allows the LSTM to model longer range temporal dependencies.




2. 

By quantizing the onset times, our ordering technique (see subsections 3.2 and 3.3), which orders first by time and then by pitch, will more consistently represent those onsets which are close enough to be considered practically simultaneous.








The results in Table 3 are now in the form of mean log-likelihood per note, rather than per time step, as before. In the setup of [1], a uniformly random prediction would give a log likelihood of  -\log(2^{d})  (we assume no unison intervals) where  d  is the number of possible notes. For  d=88  notes (spanning the full piano keyboard range of A0 to C8) as in [1], this number is approximately  -61 . For our new problem however, a uniformly random prediction will have a mean log-likelihood per note of  -\log(d)  which is approximately  -4.47  for  d=88 . Overall then, the results in Table 3 are qualitatively similar to the previous results, after accounting for the expected difference of scale.




Note that it is not practical to compare with the previous piano-roll algorithms in this case. It turns out that the greatest common divisor of note durations in our data dictates a minimum temporal resolution of 480 “ticks” per quarter note, rendering those algorithms impractical (note that the piano roll format used in the previous work and in subsection 4.2 used a resolution of an eighth note, or two ticks per quarter note).




Importantly however, we can generate music with an arbitrarily complex rhythmic structure. We generated a large number of example outputs by sampling from our model given the rhythmic structure from each of the test set pieces contained in the MuseData corpus.66
              6
              
              
              
            Our data and output audio samples: attr /Border [0 0 0]
/C [0 0 0]
/H/I/Subtype/Link
/A ¡¡ /S/URI /URI (http://bit.ly/1PqNTJ2) ¿¿
user http://bit.ly/1PqNTJ2
We also included a single sample output in the supplementary material, two bars of which are notated in Figure 2.




We also attempted to visually identify some of the structure we have captured. For the pooled and augmented model, we visualized the embedding matrix which linearly maps the raw inputs into what in NLP would be termed a latent semantic representation. A clear structure is visible in Figure 3. The model has discovered the functional similarity of notes separated by an interval of one or more octaves. This is interesting given that all notes are orthogonal in the raw input representation, and moreover that the training was unsupervised. In NLP, similar phenomena have been observed [8], as well as more sophisticated relations such as (in embedding space) “Queen - King + brother  \approx  sister”. We tried to identify similar higher order relationships in our embedding, by comparing intervals, analyzing mapped counterparts to the triads of the circle of fifths, etc., but the only clear relationship we discovered that of the octave, described above. This does not mean the model hasn’t identified these relationships however, since the embedding is only the first layer in a multi-layer model.








5 Summary and Outlook



Figure 2: 

Two bars of the model’s output, featuring a relatively complex rhythmic sequence which occurs 52 seconds into the audio sample included in the supplementary material.



We have presented a model which reduces the problem of polyphonic music modelling to one of modelling a temporal sequence of univariate categorical variables. By doing so, we were able to apply state of the art neural language models from natural language processing. We further obtain a relatively large improvement in performance by augmenting the training data with transpositions of the pieces through all musical keys — a simple but effective approach which is directly applicable to all algorithms in this domain. Finally, we obtain a moderate additional improvement by pooling data from various sources. An important feature of our approach is its generality in terms of rhythmic structure — we can handle any fixed rhythmic structure and are not restricted to a uniform discretization of time as in a piano roll format. This lead us to derive a new benchmark data set, which we believe will be useful for further advancing the state of the art in algorithmic composition. Future work could 1) model the rhythmic information, rather than conditioning on it as we do here, 2) provide a mechanism for user constraints on the output, as has been done with Markov models by applying branch and bound search techniques [27], or 3) introduce longer range dependencies and motif discovery using attentional models (see e.g. [28]).



 Refer to caption 
Figure 3: 

Correlations between the columns of the learned embedding matrix, which maps inputs to higher dimensional “semantic” representations. The row/column labels can be seen by zooming in on an electronic copy: the last 5 rows/columns correspond to the last five rows of the input (upper) part of Figure 1 (b), the remaining rows/columns correspond to sequential midi numbers. The off-diagonal stripes suggest that the model has discovered the importance of the octave.





6 Acknowledgments



We gratefully acknowledge NVIDIA Corporation for donating the Tesla K40 GPU used in this work.






References



      
[1]

Jose D. Fernandez and Francisco J. Vico.


Ai methods in algorithmic composition: A comprehensive survey.


J. Artif. Intell. Res. (JAIR), 48:513–582, 2013.



      
[2]

A.D. Patel.


Music, Language, and the Brain.


Oxford University Press, 2010.



      
[3]

Ciprian Chelba, Tomas Mikolov, Mike Schuster, Qi Ge, Thorsten Brants, and
Phillipp Koehn.


One billion word benchmark for measuring progress in statistical
language modeling.


CoRR, abs/1312.3005, 2013.



      
[4]

Alex Graves.


Generating sequences with recurrent neural networks.


CoRR, abs/1308.0850, 2013.



      
[5]

Alex Mathews, Lexing Xie, and Xuming He.


SentiCap: generating image descriptions with sentiments.


In The Thirtieth AAAI Conference on Artificial Intelligence
(AAAI-16), Phoenix, USA, feb 2016.



      
[6]

Christopher D. Manning and Hinrich Schütze.


Foundations of Statistical Natural Language Processing.


MIT Press, Cambridge, MA, USA, 1999.



      
[7]

Sepp Hochreiter and Jürgen Schmidhuber.


Long short-term memory.


Neural Computation, 9(8):1735–1780, November 1997.



      
[8]

Jeffrey Pennington, Richard Socher, and Christopher D. Manning.


Glove: Global vectors for word representation.


In Empirical Methods in Natural Language Processing (EMNLP),
pages 1532–1543, 2014.



      
[9]

Christopher M. Bishop.


Pattern Recognition and Machine Learning (Information Science
and Statistics).


Springer, 1 edition, October 2007.



      
[10]

Nicolas Boulanger-Lewandowski, Yoshua Bengio, and Pascal Vincent.


Modeling temporal dependencies in high-dimensional sequences:
Application to polyphonic music generation and transcription.


In Proceedings of the Twenty-ninth International Conference on
Machine Learning (ICML’12). ACM, 2012.



      
[11]

Michael C. Mozer.


Neural network music composition by prediction: exploring the
benefits of psychoacoustic constraints and multi-scale processing.


In Connection Science, pages 247–280, 1994.



      
[12]

Roger Shepard.


Geometrical approximations to the structure of musical pitch.


Psychological Review, 89:305–333, 1982.



      
[13]

Moray Allan and Christopher K. I. Williams.


Harmonising chorales by probabilistic inference.


Advances in Neural Information Processing Systems 17, 2005.



      
[14]

Douglas Eck and Juergen Schmidhuber.


A first look at music comp
  - rev_ev_028a655c3e536e8006056a7f · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [32000, 40000): osition using lstm recurrent neural
networks.


Technical report, 2002.



      
[15]

Mark Granroth-Wilding and Mark Steedman.


Statistical parsing for harmonic analysis of jazz chord sequences.


In Proceedings of the International Computer Music Conference,
pages 478–485. International Computer Music Association, 2012.



      
[16]

W. Bas De Haas, Jose Pedro Magalhaes, Remco C. Veltkamp, and Frans Wiering.


HARMTRACE: Improving Harmonic Similarity Estimation Using Functional
Harmony Analysis.


In ISMIR, 2011.



      
[17]

Wojciech Zaremba, Ilya Sutskever, and Oriol Vinyals.


Recurrent neural network regularization.


CoRR, abs/1409.2329, 2014.



      
[18]

Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan
Salakhutdinov.


Dropout: A simple way to prevent neural networks from overfitting.


J. Mach. Learn. Res., 15(1):1929–1958, January 2014.



      
[19]

Radford M. Neal.


Connectionist learning of belief networks.


Artif. Intell., 56(1):71–113, July 1992.



      
[20]

Hugo Larochelle and Iain Murray.


The neural autoregressive distribution estimator.


JMLR: W&CP, 15:29–37, 2011.



      
[21]

Zhe Gan, Chunyuan Li, Ricardo Henao, David E Carlson, and Lawrence Carin.


Deep temporal sigmoid belief networks for sequence modeling.


In C. Cortes, N.D. Lawrence, D.D. Lee, M. Sugiyama, and R. Garnett,
editors, Advances in Neural Information Processing Systems 28, pages
2458–2466. Curran Associates, Inc., 2015.



      
[22]

B. Schölkopf, C. Burges, and V. Vapnik.


Incorporating invariances in support vector learning machines.


Artificial Neural Networks — ICANN’96, 1112:47–52, 1996.



      
[23]

Y. LeCun, L. Bottou, Y. Bengio, and P. Haffner.


Gradient-based learning applied to document recognition.


Proceedings of the IEEE, 86(11):2278–2324, November 1998.



      
[24]

Diederik P. Kingma and Jimmy Ba.


Adam: A method for stochastic optimization.


CoRR, abs/1412.6980, 2014.



      
[25]

Raunaq Vohra, Kratarth Goel, and J. K. Sahoo.


Modeling temporal dependencies in data using a DBN-LSTM.


In 2015 IEEE International Conference on Data Science and
Advanced Analytics, DSAA 2015, Campus des Cordeliers, Paris, France,
October 19-21, 2015, pages 1–4. IEEE, 2015.



      
[26]

Graham E. Poliner and Daniel P. W. Ellis.


A discriminative model for polyphonic piano transcription.


EURASIP J. Adv. Sig. Proc., 2007, 2007.



      
[27]

F. Pachet and P. Roy.


Markov constraints: steerable generation of markov sequences.


Constraints, 16(2):148–172, March 2011.



      
[28]

Minh-Thang Luong, Hieu Pham, and Christopher D. Manning.


Effective approaches to attention-based neural machine translation.


CoRR, abs/1508.04025, 2015.



    




Supplementary Material

Modelling Symbolic Music: Beyond the Piano Roll



Appendix A Data



A.1 Introduction



In this appendix we provide an overview of the symbolic music datasets we offer in pre-processed form11
              1
              
              
              
            The data is available for download here: attr /Border [0 0 0]
/C [0 0 0]
/H/I/Subtype/Link
/A ¡¡ /S/URI /URI (http://bit.ly/1PqNTJ2) ¿¿
user http://bit.ly/1PqNTJ2 . Note that the source of these datasets is the same set of midi files used in [1], which also provides pre-processed data. That work provided “piano roll” representations, which essentially consist of a regular temporal grid (of period one eighth note) of on/off indicators for each midi note number. While the piano roll is an excellent simplified music format for early investigations into symbolic music modelling, it does have several limitations, as discussed in the main text. To name one such limitation, the piano roll format does not explicitly represent note endings, and therefore cannot differential between, say, two successive eighth notes, and a single quarter note.




To address these limitations, we have extracted additional information from the same set of midi files. Our goal is to represent the performance (or sounding) of notes by when they begin and end, rather than whether they are sounding or not at each time on a regular grid. The representation we adopt consists of sets of five-tuples, each of which describes the sounding (and termination) of a single note. Each such note event is represented by the following integers:


• 

piece number (corresponding to a midi file),




• 

track (or part) number, defined by the midi channel in which the note event occurs,




• 

midi note number, ranging 0-127 according to the midi standard, and 22-105 inclusive for the data we consider here,




• 

note start time, in “ticks”, (2400 ticks = 1 beat = one quarter note),




• 

note end time, also in ticks.





We split the pieces into the same three (train/validation/test) splits as used in [1].




Please refer to the data archive itself1 for a detailed description of the format.




A summary of the four datasets is provided in Table 1.






A.2 Preprocessing



We applied the following processing steps and filters to the raw midi data.


• 

Combination of piano “sustain pedal” signals with key press information to obtain equivalent individual note on/off events.




• 

Removal of duplicate/overlapping notes which occur on the same midi channel (while not technically allowed, this still occurs in real midi data due to the permissive nature of the midi file format). Unfortunately, this step is ill posed, and different midi software packages handle this differently. Our approach involves processing notes sequentially in order of start time, and ignoring those note events that overlap a previously added note event.




• 

Removal of midi channels with less than two note events (these occurred in the MUS dataset, and were always information tracks containing authorship information and acknowledgements, etc.).




• 

Removal of percussion tracks. These occurred in some of the Haydn symphonies and Bach Cantatas contained in the MUS dataset. It is important to filter them as the percussion instruments are not pitched, and hence the midi numbers in these tracks are not comparable with those of pitched instruments, which we aim to model.




• 

Re-sampling of the timing information to a resolution of 2400 ticks per quarter note, as this is the lowest common multiple of the original midi file resolutions (see Table 1).










A.3 Exploratory analysis



We provide some basic exploratory plots in figures 1–4.




The Note Distribution and Number of Notes Per Piece plots are self explanatory.




Note that the Number of Parts Per Piece (lower left sub figure) is fixed at one for the entire JSB dataset. This is due to an unfortunate lack of midi track information in these files, many of which are in fact four part harmonies. The pieces in the NOT dataset feature either one part (in the case of pure melodies) or two (in the case of melodies with associated chord accompaniments). The PMD dataset features up to six parts (for a three-part Bach fugue in which left and right hands are tracked separately). MUS features up to 27 parts (for Bach’s St. Matthew’s Passion). Note that this information is for future reference only — we have yet to take advantage of the part information in our models.




The least obvious sub-figures are those on the lower-right labeled Peak Polyphonicity Per Piece. Polyphonicity simply refers to the number of simultaneously sounding notes, and this number can be rather high. For the PMD data, this is mainly attributable to musical “runs” which are performed with the piano sustain pedal depressed, for example in some of the Liszt pieces. For the MUS data, this is mainly due to the inclusion of large orchestral works which feature many instruments.








References



      
[1]

Nicolas Boulanger-Lewandowski, Yoshua Bengio, and Pascal Vincent.


Modeling temporal dependencies in high-dimensional sequences:
Application to polyphonic music generation and transcription.


  - rev_ev_ce0366c09d3d861f54c90fb7 · wrk_3e283f68e86d1772e5a9fd98 · parsed_3c45667f417b0f2f9183c409 [40000, 41021): 
In Proceedings of the Twenty-ninth International Conference on
Machine Learning (ICML’12). ACM, 2012.



      
[2]

Graham E. Poliner and Daniel P. W. Ellis.


A discriminative model for polyphonic piano transcription.


EURASIP J. Adv. Sig. Proc., 2007, 2007.



      
[3]

Moray Allan and Christopher K. I. Williams.


Harmonising chorales by probabilistic inference.


Advances in Neural Information Processing Systems 17, 2005.



      
[4]

www.musedata.org.



      
[5]

ifdo.ca/~seymour/nottingham/nottingham.html.



    







 Dataset	
Long Name	
Source	
Total Pieces	
Midi Resolution	


 PMD	
piano-midi.de	
[2, 1]	
124	
480	




JSB	
J.S Bach Chorales	
[3, 1]	
382	
100	


MUS	
MuseData	
[4, 1]	
783	
240	


NOT	
Nottingham	
[5, 1]	
1037	
480	



Table 1: 

A summary of the datasets used in this study.













Figure 1: Summary of the PMD dataset.










Figure 2: Summary of the JSB dataset.










Figure 3: Summary of the NOT dataset.










Figure 4: Summary of the MUS dataset.




  - rev_ev_3eaa2ad9213af52251103bf6 · wrk_d3a2e4406ecc1c32ee34c3dc · parsed_5a467d3950f75eba1b0fffc5 [0, 8000): 
End-to-End Piano Performance-MIDI to Score Conversion with Transformers


Abstract

    
The automated creation of accurate musical notation from an expressive human performance is a fundamental task in computational musicology.
To this end, we present an end-to-end deep learning approach that constructs detailed musical scores directly from real-world piano performance-MIDI files.
We introduce a modern transformer-based architecture with a novel tokenized representation for symbolic music data.
Framing the task as sequence-to-sequence translation rather than note-wise classification reduces alignment requirements and annotation costs, while allowing the prediction of more concise and accurate notation.
To serialize symbolic music data, we design a custom tokenization stage based on compound tokens that carefully quantizes continuous values.
This technique preserves more score information while reducing sequence lengths by  3.5\times  compared to prior approaches.
Using the transformer backbone, our method demonstrates better understanding of note values, rhythmic structure, and details such as staff assignment.
When evaluated end-to-end using transcription metrics such as MUSTER, we achieve significant improvements over previous deep learning approaches and complex HMM-based state-of-the-art pipelines.
Our method is also the first to directly predict notational details like trill marks or stem direction from performance data.
Code and models are available on GitHub.

  










1 Introduction



Creating structured musical scores from human performance recordings is a challenging task with a significant number of downstream applications in areas such as alignment [1], score-following, education, and archiving.




Human performances are typically represented as performance-MIDI (P-MIDI) files, as they can be easily recorded from MIDI instruments or generated from audio by automated transcription systems [2, 3].
In contrast, high-quality scores in standard sheet music formats such as MusicXML [4] are much less commonly available and generally require creation by human experts.




Performance-MIDI-to-Score conversion (PM2S) is complex, encompassing several lower-level tasks like note value prediction, tempo regression, rhythm quantization, voice assignment, and typesetting details, including ornaments and note stems.
As a result, PM2S and its sub-tasks have remained an active research topic and popular application of computational methods for over 30 years [5].




While early approaches relied on classical modeling and hand-crafted processing [6], research gradually shifted towards statistical methods based on Hidden Markov Models (HMMs) augmented with heuristics.




Cogliati et al. [7] run an HMM-based meter estimation [8] with beat-snapping heuristics to quantize note timings, before outputting LilyPond [9] notation.
HMM variants were also used for estimating staff placement [10] and rhythm quantization [11, 12], where the outputs of multiple models are merged into a final prediction with improved accuracy.
To complement onset timing quantization, a method for note value recognition based on Markov random fields was introduced by Nakamura et al. [13].
Building upon these advances, Shibata et al. [14] combined prior systems with hand-crafted non-local statistics to improve estimates of global attributes such as piece tempo and time signatures.
While these approaches yield state-of-the-art performance, they are composed of a complex web of interdependent components, rely on human-designed priors, and are not trained end-to-end.
Thus, more recent work has attempted to tackle PM2S using deep learning.




So far, the scarcity of high-quality labeled data has limited its use to scenarios with cheaper labels, leading to a focus on synthetic data [15, 16], sub-tasks like pitch-spelling [17], note value quantization and voicing [18], or beat tracking [19, 20].
Beat tracking, in particular, has seen significant progress by combining CRNNs with beat in-filling via dynamic programming [19].
The CRNN also predicts other score attributes such as key and time signatures.
Unfortunately, beat-tracking makes overly restrictive assumptions about the regularity of the underlying performance data and struggles with real-world human recordings.




Another challenge is the representation of symbolic music data for machine learning models.
Monophonic sequences are often captured as Lilypond [9, 15], ABC [21], Humdrum-derived [22, 16], or custom CTC-friendly [16] character sequences.
For polyphonic data, piano rolls [23, 2], MIDI-derived tokens [24, 25, 26], and custom MusicXML tokens [27] are the most common representations.




To create more compact encodings, Zeng et al. [28] and Dong et al. [29] use compound tokens and represent MIDI attributes in separate streams, shortening sequence lengths.




Our proposed approach continues the progression of PM2S systems towards end-to-end learned approaches and overcomes several limitations of prior systems based on deep learning, making the following key contributions:


• 

We cast PM2S as an end-to-end sequence-to-sequence translation task, developing a transformer to
enable accurate prediction of global attributes (e.g., meter) that require understanding of long-term dependencies.




• 

Relaxed annotation requirements compared to prior deep learning methods, using only beat-level alignment for training. We can additionally leverage unmatched MusicXML data without corresponding P-MIDI.




• 

We introduce a compact and extensible tokenization scheme for P-MIDI and MusicXML data, allowing the backbone model to directly translate tokenized P-MIDI into MusicXML tokens and enabling the generation of detailed score features such as ornaments.




• 

We demonstrate superior performance on quantitative error metrics like MUSTER, with our approach surpassing prior deep learning models and the highly optimized, complex state-of-the-art.










2 Methodology



2.1 Task definition



Our end-to-end PM2S system directly converts an unstructured P-MIDI file into a highly readable MusicXML score.
P-MIDI files only contain information about note timing (onsets, offsets), pitch, and velocity.
The input to a PM2S system is thus defined by the following sequence:




	
 \mathbf{X}=\{\left(p_{i},o_{i},d_{i},v_{i}\right)\}_{i=1}^{N_{\text{perf}}}, 	
	
(1)	


with MIDI pitch  p_{i} , onset  o_{i}  and duration  d_{i}  in seconds, and velocity  v_{i}  for each of the  N_{\text{perf}}  performance notes.




In contrast to existing methods, which often cast PM2S as a note-wise classification task [19, 18], we do not assume a one-to-one correspondence between notes in the performance and the score.
This is crucial in scenarios with trills or misplayed notes, where one-to-one matchings are impossible.
Consequently, we predict a new output note sequence from scratch that includes a full set of MusicXML attributes for each note in the score:




	
 \vskip-3.00003pt\mathbf{Y_{q}}=\{\left(p_{j},mo_{j},md_{j},ml_{j}\right)\}_{j=1}^{N_{\text{score}}} 	
	
(2)	





	
 \vskip-1.49994pt\mathbf{Y_{v}}=\{\left(h_{j},vo_{j}\right)\}_{j=1}^{N_{\text{score}}} 	
	
(3)	





	
 \mathbf{Y_{o}}=\{\left(t_{j},s_{j},sd_{j},g_{j},a_{j}\right)\}_{j=1}^{N_{\text{score}}} 	
	
(4)	





	
 \vskip-1.49994pt\mathbf{Y}=(\mathbf{Y_{q}},\mathbf{Y_{v}},\mathbf{Y_{o}}), 	
	
(5)	


where  \mathbf{Y_{q}}  comprises attributes related to pitch  p_{j}  and quantized timings for the musical onset time  mo_{j} , musical duration  md_{j} , and measure length  ml_{j} .
 \mathbf{Y_{v}}  collects vertical positioning information, such as staff placement/hand  h_{j} , and MusicXML voice number  vo_{j} .
Finally,  \mathbf{Y_{o}}  covers performance annotations, ornamentation, and typesetting details like trill  t_{j} , staccato  s_{j} , stem direction  sd_{j} , grace note  g_{j} , and accidentals  a_{j} .
Predicting these additional attributes enables creating more concise an
  - rev_ev_ea684abdcd3ae197a8875e33 · wrk_d3a2e4406ecc1c32ee34c3dc · parsed_5a467d3950f75eba1b0fffc5 [8000, 16000): d accurate notation.
 \mathbf{X}  and  \mathbf{Y}  are sorted by ascending onset/offset, pitch, and duration, yielding a unique serialized representation even for complex polyphony.






2.2 Tokenization scheme



To efficiently represent input  \mathbf{X}  and output  \mathbf{Y} , we introduce a systematic tokenization for P-MIDI files and MusicXML scores.
The key objective of a tokenization algorithm is to retain as much information from the original sequence as possible within a compact sequence length and vocabulary size.
Thus, we adopt a parallel token stream paradigm [28]; a separate token stream is constructed for each of the four input attributes given in Eq. (1) and the eleven output attributes in Eq. (5).
As a result, each note occupies only one timeslot.
The final vocabulary sizes and parameter ranges are shown in Table 1.




For P-MIDI, we adopt a strategy similar to [19] and use 128 pitch tokens, 8 quantized velocity tokens, and quantize delta onsets and durations into 200 buckets.
To achieve high resolution for small values while covering times up to 8 seconds without clipping, we apply a  log -transform before bucketing onsets and durations, implementing a continuous version of multi-resolution quantization [28].




We pay particular attention to the MusicXML tokenization.
While binary and categorical attributes, such as stem direction and staff assignment, are easily tokenized, continuous values like onsets and durations demand more care.
The encoding of musical timing and positioning significantly impacts score quality.
To find a good trade-off between vocabulary size and the ability to correctly represent common note durations and onsets, we conducted a search over bucket sizes.
Consequently, we opt to quantize musical time into  \frac{1}{24} th fractions, diverging from previous approaches, which rely on powers of 2 or smaller denominators [18, 28, 30].
Our parameterization accurately represents 98.6% of notes in the ASAP dataset with 97 tokens, compared to just 85.4% using powers of 2 up to 256.




Encoding absolute musical onsets into tokens poses another challenge.
Direct quantization of absolute positions is infeasible due to the large range of positions required, while delta encoding similar to MIDI quickly leads to drift issues and misalignment with



 A diagram of our model architecture, showing how encoder and decoder stacks predict the next tokens. 
Figure 1: Model architecture overview. We use a standard Roformer encoder-decoder model [31] with custom token embedding and projection layers. Each token stream is embedded separately, then a constant-size shared embedding is created via summation. The backbone model architecture remains unchanged compared to models applied to NLP or other sequence-to-sequence learning tasks. In this illustration, depth symbolizes the time direction.





Parameter	
 \boldsymbol{N_{vocab}} 	
Range/Values	


Input Parameters	


Pitch ( p_{i} )	
128	
 [0,127] 	


Onset ( o_{i} )	
200	
 [0,8] 	


Duration ( d_{i} )	
200	
 [0,8] 	


Velocity ( v_{i} )	
8	
 [0,127] 	


Output Parameters	


Pitch ( p_{j} )	
128	
 [0,127] 	


Musical Onset ( mo_{j} )	
145	
 [0,6] 	


Musical Duration ( md_{j} )	
97	
 [0,4] 	


Measure Length ( ml_{j} )	
146	
 [0,6]\cup\{\text{false}\} 	





Hand/Staff ( h_{j} ), Trill ( t_{j} ),	


Grace ( g_{j} ), Staccato ( s_{j} )	

	
2 each	
boolean	


Voice ( vo_{j} )	
8	
 [1,8] 	


Stem ( sd_{j} )	
3	
{up, down, none}	


Accidental ( a_{j} )	
6	
{\musDoubleFlat, \fl, \na, \sh, \musDoubleSharp, none}	


Table 1: Parameter specifications for input/output representations. The rightmost column details the range or set of representable values for each attribute. Continuous values outside the range are clipped before tokenization.


measure boundaries and the musical grid.
Thus, we adopt a hybrid approach representing absolute positions using two tokens;  mo_{j}  encodes the note’s position relative to the start of the current measure, and  ml_{j}  stores the preceding measure’s length for the first note in each measure or is set to false otherwise.
Combined,  mo_{j}  and  ml_{j}  enable the reconstruction of absolute musical times, including correct bar lines and most time signatures.
During score creation, bar lines are used to split and tie notes crossing measure boundaries, recovering most ties, and rests are added to fill any gaps in voices.




Since input and output streams are not necessarily the same length, we also insert space tokens ( sp_{j} ) where required for alignment (see also Section 3.1.2).
The space tokens differ from typical end-of-sequence padding or masking tokens in Transformers, as they are predicted during inference and attention to these positions is not masked.






2.3 Model architecture



By adopting a unified autoregressive Transformer encoder-decoder model [32] to directly translate tokenized P-MIDI into MusicXML tokens (as depicted in Figure 1), we diverge from existing deep learning models for PM2S, which used subtask-specific LSTMs [33] or CRNNs.
Our choice is driven by the transformer’s ability to scale to large datasets and to handle long-range dependencies, which are crucial for predicting piece-wide attributes like meter.




To interface with parallel token streams, our model introduces custom embedding and projection modules.
First, each attribute-specific token stream is mapped into a constant-size 512-dimensional embedding space.
The results are then summed and normalized using LayerNorm [34] to form a constant-size shared embedding, independent of the token stream count.




The backbone model itself follows the original architecture described by Vaswani et al. [32] and consists of symmetrically arranged encoder and decoder stacks.
Each stack comprises four layers, eight attention heads, and a model dimension of 512.
To optimize performance, we adopt rotary positional encodings [31], pre-norm [35], and SwiGLU activations [36] with an inner dimension of 3072 for the position-wise feed-forward network.
At the end of the decoder, a set of linear layers projects the final hidden state into one output logit distribution per token stream.






2.4 Training & inference details



To optimize our model parameters, we break down the loss computation into two stages and first compute per-timestep losses  \mathcal{L}_{j} , before summing along the sequence position.
At each timestep  j , our model performs 12 separate classification tasks, one for every token stream in  \mathbf{Y}  and one for the space token  sp_{j} .




We compute the cross entropy (CE) loss for each output token stream  y  and the space token stream.
For timesteps with spacing token  sp_{j} , the loss is calculated only for the space token stream since the labels for all other tokens are undefined.
The full loss computation is thus:




	
 \displaystyle\mathcal{L}_{y,j} 	
 \displaystyle=\text{CE}\left(\hat{y}_{j},y_{j}\right) 	
	
(6)	


	
 \displaystyle\mathcal{L}_{j} 	
 \displaystyle=\begin{cases}\text{CE}\left(\hat{sp}_{j},1\right)&\text{for }sp_{j}=1,\\
\sum_{y\in{\mathbf{Y}}}\mathcal{L}_{y,j}+\text{CE}\left(\hat{sp}_{j},0\right)&\text{otherwise}.\end{cases} 	
	
(7)	


	
 \displaystyle\mathcal{L} 	
 \displaystyle=\sum_{j=1}^{N_{\text{score}}}\mathcal{L}_{j}. 	
	
(8)	





We train our model for 40,000 steps using the AdamW optimizer [37].
The learning rate follows a cosine learning rate decay schedule with linear warmup over the first 4,000 steps to a maximum learning rate of 3e-4.
Gradients are clipped to a maximum value of 0.5.
We use a batch size of 32 and the training sequence length is 512 timesteps.




To parallelize training, transformers are often trained with teacher forcing.
However, exposure bias [38] can lead to lower-than-expected performance at inference time, especially in the low-data regime.
We find that heavy dropout [39] during training to expose the model to only 25% of the preceding output tokens addresses this problem.




During inference, we 
  - rev_ev_02e0bd72be964f974ef90bf1 · wrk_d3a2e4406ecc1c32ee34c3dc · parsed_5a467d3950f75eba1b0fffc5 [16000, 24000): employ greedy top-1 decoding as it provides better performance than alternatives.
To handle songs with more than 512 notes, we partition the input into chunks of 512 notes each, ensuring a 64-note overlap between consecutive segments.
Sufficient overlap eliminates abrupt changes at the segment boundaries and is essential for generating temporally coherent scores.








3 Experiments



3.1 Data



3.1.1 Datasets



Unlike prior PM2S systems [18, 14, 19], we do not use the MAPS [40] dataset in our experiments, as performance data contained therein is not representative of real-world P-MIDI11
                1
                
                
                
              The underlying data is score-derived and has been manually adjusted to represent aspects of performance and score at the same time. This leads to information leakage as highly regular onset/offset alignment remains in the ‘performance’ data. Details of the laborious alignment process are available at http://www.piano-midi.de/technic.htm..
Furthermore, its musical scores are only available in the MIDI format, which lacks representational capacity compared to MusicXML.
Thus, MAPS scores do not effectively capture many aspects of musical notation.




To overcome these limitations, we use the ASAP dataset [41] for training and evaluation.
It contains 1067 pieces of P-MIDI recorded from expert piano performances and corresponding high-fidelity MusicXML scores.
Performance and scores are aligned with beat-level annotations, which are significantly cheaper to obtain than note-level alignments.
We also observed that, on average, MusicXML scores contain 2.6% fewer notes than associated P-MIDI.
These discrepancies are typically caused by misplayed notes and trills, again highlighting the importance of a flexible approach that is not reliant on one-to-one correspondences and can handle a wide variety of notation features.




After manually inspecting the dataset, we reject 100 instances due to poor alignment or data corruption, leaving 967 performances.
We perform only minimal preprocessing, focusing on removing non-sounding notes from the score.
This includes merging tied notes into a single, longer note and removing notes with the MusicXML print-object=no attribute, as they would not be visible to a human performer.




To guarantee non-overlapping sets with robust evaluation across all composers in the dataset, dataset splits are created using the following procedure:




For each composer, we select one piece as a test piece and use all performances of this piece for the test set, yielding 59 instances.
90% of all remaining pieces are used in the training set and 10% in the validation set.
Table 2 shows the resulting full dataset split statistics.




To complement this labeled dataset, we also construct an unpaired dataset consisting of 58,646 public domain MusicXML files from Musescore, without corresponding P-MIDI.
These scores are filtered for overlap with the labeled dataset to avoid data leakage.






Dataset	
Train	
Validation	
Test	
Total	


Performances	
822	
86	
59	
967	


Distinct pieces	
176	
16	
14	
206	


P-MIDI Notes ( \boldsymbol{10^{3}} )	
2510	
300	
220	
3030	


Score Notes ( \boldsymbol{10^{3}} )	
2462	
295	
215	
2972	


Table 2: Dataset statistics for ASAP [41] after excluding instances with mismatched annotations.




3.1.2 Training batch construction



All training batches consist of 32 sequences of 512 notes each, equally split between labeled and unpaired datasets.
To sample instances from these heterogeneous datasets, we adopt two different procedures.




Labeled data. We first use the beat-level correspondences to coarsely align input and output sequences by sorting notes into inter-beat intervals according to their onset time.
Although this correspondence is exact for the MusicXML score data, human performances introduce variations to the P-MIDI data, causing some notes to not align perfectly with annotated beats.
As a result, performance notes that occur shortly before the annotated beat time may musically belong into the next inter-beat interval and vice-versa.
To solve this issue, we follow a greedy optimization strategy that minimizes mismatched pitches between performance and score in each beat interval.
If a performed note occurred within 50ms of a beat, and moving it to the previous/next inter-beat-interval reduces the number of mismatched pitches in both intervals, the move is performed.
Where necessary for alignment, we add spacing tokens ( sp_{j} ) at the end of inter-beat intervals.
Given correct beat annotations, this procedure yields good alignment even in non-trivial situations like trills, where multiple MIDI notes correspond to just one MusicXML note.




Unpaired data. In this case, only MusicXML data is available.
This could be used to simply pre-train the decoder stack in an autoregressive fashion; however, we found this procedure to be ineffective.
We thus aim to incorporate the encoder into the training process and construct a surrogate input token stream by reusing the output pitch tokens  p_{j}  as input for the encoder model  p_{i}  and mark the input sequence using conditioning tokens  c_{i} .
All other input tokens ( o_{i} ,  d_{i} , and  v_{i} ) are masked.
As demonstrated in Section 3.4, this significantly enhances the effectiveness of training on unpaired data.
Without input timing and velocity streams, the model has far less information to make predictions.
To make the learning objective more feasible, we decrease the prior-token dropout probability to 50% (compared to 75% for paired data), improving training efficiency without compromising inference time behavior (see also Section 2.4).
Similar to conditioning masks in diffusion models, we also feed a binary token ( c_{i} ) to the encoder which indicates that no real P-MIDI conditioning information from the labeled dataset is provided, resolving ambiguity about whether input tokens are masked/dropped out or simply not available.
The addition of this token improves the effectiveness of training on unlabeled data (see Table 6).
When training on labeled data and during inference, its embedding is set to  \mathbf{0}  and can thus be omitted.






3.1.3 Data augmentation



During training, four types of data augmentation are used to combat overfitting:


• 

Transposition: Shift all pitches in the input and output up or down by up to 12 semitones; notes falling outside the MIDI pitch range are shifted inward by one octave. Accidentals are modified accordingly, following [17].




• 

Global tempo: Change the timing data of the input MIDI notes by a factor of  \lambda\sim\mathcal{U}(0.8,1.2) .




• 

Duration jitter: To simulate human performance variations, performed note durations are additionally rescaled by a small amount of noise  \sim\mathcal{U}(0.95,1.05) .




• 

Onset jitter: All between-note intervals of the input MIDI are changed according to 

 \tilde{o}_{i+1}-\tilde{o}_{i}=(o_{i+1}-o_{i})\cdot\mathcal{N}(1,{0.05}^{2}) .










	
MUSTER [14]	
ScoreSimilarity [42, 27]	


Method	
 \boldsymbol{\mathcal{E}_{\text{p}}} 	
 \boldsymbol{\mathcal{E}_{\text{miss}}} 	
 \boldsymbol{\mathcal{E}_{\text{extra}}} 	
 \boldsymbol{\mathcal{E}_{\text{onset}}} 	
 \boldsymbol{\mathcal{E}_{\text{offset}}} 	
 \boldsymbol{\mathcal{E}_{\text{avg}}} 	
 \boldsymbol{\mathcal{E}_{\text{miss}}} 	
 \boldsymbol{\mathcal{E}_{\text{extra}}} 	
 \boldsymbol{\mathcal{E}_{\text{dur.}}} 	
 \boldsymbol{\mathcal{E}_{\text{staff}}} 	
 \boldsymbol{\mathcal{E}_{\text{stem}}} 	
 \boldsymbol{\mathcal{E}_{\text{spell.}}} 	


Neural Beat Tracking (improved) [19]	
2.02	
6.81	
9.01	
68.28	
54.11	
28.04	
17.10	
17.67	
66.98	
6.86	
-	
9.71	


MuseScore [43]	
2.41	
7.35	
9.64	
47.90	
49.44	
23.35	
16.17	
16.74	
55.23	
21.87	
29.87	
9.69	


Finale [44]	
2.47	
10.10	
13.46	
31.85	
45.34	
20.64	
14.72	
16.43	
53.35	
21.79	
26.74	
15.34	


HMMs + Heuristics (J-Pop) [14]†	
2.09	
6.38	
8.67	
25.02	
29.21	
14.27	
10.80	

  - rev_ev_66d8c8d5fd9ea26e8aa1cf30 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [0, 8000): 
Learning Hierarchical Metrical Structure Beyond Measures


Abstract

    
Music contains hierarchical structures beyond beats and measures. While hierarchical structure annotations are helpful for music information retrieval and computer musicology, such annotations are scarce in current digital music databases. In this paper, we explore a data-driven approach to automatically extract hierarchical metrical structures from scores. We propose a new model with a Temporal Convolutional Network-Conditional Random Field (TCN-CRF) architecture. Given a symbolic music score, our model takes in an arbitrary number of voices in a beat-quantized form, and predicts a 4-level hierarchical metrical structure from downbeat-level to section-level. We also annotate a dataset using RWC-POP MIDI files to facilitate training and evaluation. We show by experiments that the proposed method performs better than the rule-based approach under different orchestration settings. We also perform some simple musicological analysis on the model predictions. All demos, datasets and pre-trained models are publicly available on Github11
          1
          
          
          
        https://github.com/music-x-lab/Hierarchical-Metrical-Structure.

  










1 Introduction



Music contains rich structures at different levels, and the structure annotations play an important role in music understanding [1, 2] and generation [3, 4]. Progress has been made in music structure analysis on certain levels, like beat tracking [5, 6, 7], downbeat detection [8, 9, 10, 11] and part segmentation [12, 13, 14, 15]. These levels of structures are often inter-connected with each other, and can be described in a hierarchical way. For example, a part may contain several sections, each containing several measures. Measures can be further decomposed into beats.




Several views of hierarchical music structures are formally discussed in the Generative Theory of Tonal Music (GTTM) [16], including the grouping structure, the metrical structure, the time-span tree, and the prolongational tree, each focusing on different music properties (i.e., the grouping structure focuses more on melodic grouping while the metrical structure focuses on rhythmic patterns). Among these structures, we choose the metrical structure as the topic for two reasons: (1) For polyphonic music, the metrical structures of different voices are usually compatible, building up a common song-level metrical structure. This property makes data annotation easier and provides opportunities for self-supervision; (2) Some low-level metrical structures (e.g., beats and downbeats) are already annotated in music scores and most MIDI datasets, which can be a helpful source of supervision. In this paper, we will focus our analysis on pop songs, which often contain a well-defined hierarchy of metrical structures[17].




Our main goal is to infer the high-level metrical structures given low-level ones like beats and downbeats. The hierarchy of the metrical structure is created by recursively grouping lower metrical units into upper ones (see Figure 1 for an example). We call the grouping of measures (or other larger metrical units) a hypermeasure, and the number of units that form the group as its hypermeter [18, 19]. While some properties of beats and measures can be generalized to upper-level metrical structures, there are still many differences to take into account. Similar to the meter, the hypermeter of each layer tends to stay the same to maintain a regular rhythmic pulse, but it is not uncommon to see hypermeter changes in a piece, as shown in Figure 4. Such changes occur more often than low-level meter changes since listeners are less sensitive to long-term rhythmic regularity. Another major difference is that the decision of upper-level metrical structures requires a longer context in the time domain compared to downbeat or beat tracking.



 Refer to caption 
Figure 1: The hierarchical metrical structure of the beginning of RWC-POP No. 001. Only the main melody is shown. Despite the pick-up bar, these 4 measures are grouped into 2 hypermeasures of length 2, which are further grouped into 1 hypermeasure of length 4.


To resolve these issues, we design a new model that contains a Temporal Convolutional Network (TCN) front-end for metrical level prediction and a Conditional Random Field (CRF) decoder for joint metrical structure decoding. We design the transition of CRF hidden states to allow hypermeter changes with some penalties. To handle polyphony, the model takes an arbitrary number of voices/tracks as input, and predicts a confidence score for each track. The final prediction is a weighted average of the results from all tracks. We annotated 70 songs from the RWC-POP dataset and used them for model training and evaluation. We conduct experiments under different orchestration setups with results shown in section 4.4.






2 Related work



2.1 Downbeat and Meter Tracking



Downbeat tracking for raw audio is a well-studied task with many promising results.
Krebs et al. [8] use particle filters to find the downbeats, yielding a 2-level metrical structure.
Durand et al. [9] use an ensemble of convolutional networks to locate downbeats robustly.
Fuentes et al. [10] use skip-chain CRF and deep learning to track downbeats, noting that longer-term musical contexts can better inform downbeat tracking.
The reader is referred to Gouyon and Dixon’s review [11] for non-symbolic low-level metrical analyzers before 2005.




Notably, locating the beats and downbeats for symbolic music is not a trivial task.
Kostek et al. [20] apply neural networks and rough sets to a polyphonic symbolic piece and classify whether each note is accented or not, yielding a 2-level metrical structure (beat and downbeat).
Chuang and Su [21] use various RNNs to classify each timestep in a piano roll into non-beat, beat, or downbeat.




Another related task is time signature detection.
Benoit [22] uses symbolic-level auto-correlation to obtain a 4-level metrical structure, and ultimately extracts the meter. More auto-correlative methods [23, 24] share a similar logic, since note onsets usually display periodicity in every measure.
More recently, inner metric analysis was also used to infer the time signature by Haas et al. [25].






2.2 Music Segmentation



The task of music segmentation is to infer musically meaningful section or part boundaries from the music content. Audio-based music segmentation is usually achieved by detecting similarity or repetition of the audio spectral features.
McFee and Ellis [13] evaluate inter-time frame similarity and use spectral clustering to obtain a multi-level segmentation of music.
Salamon et al. [14] and McCallum [15] replace traditional features with pre-trained deep embeddings to estimate timbre and harmonic similarity. Tralie and McFee [26] fuse multiple similarity metrics for better prediction results.
Ullrich et al. [27] train fully supervised CNN on a segment-annotated dataset to detect segment boundaries.
See Dannenberg and Goto’s review [28] and the 2010 SOTA report by Paulus et al. [29] to learn more about audio-based music segmentations.




Segmentation of symbolic music relies more on domain knowledge of music composition.
Van der Werf and Hendriks [30] restate GTTM grouping rules in terms of Optimality Theory (OT) and design a Prolog program to find an optimal parse for short monophonic pieces.
Dai et al. [31] identify phrases as units of melodic repetition by minimizing the Structural Description Length (SDL) for the entire piece, and then extract a 2-layer hierarchy.






2.3 Hierarchical Structure Analysis



The Generative Theory of Tonal Music (GTTM) [16] discusses several views of the hierarchical music structures, but GTTM does not describe how to realize an analyzer computationally. Various efforts have been made to mechanize GTTM.
For example, Jones et al. [32] use a rule-based expert system to ob
  - rev_ev_a12511a08f34806aef650b37 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [8000, 16000): tain a 6-level metrical structure for monophonic pieces, satisfying all GTTM’s well-formedness rules while following Povel’s grid theory [33].
Rosenthal’s Machine Rhythm [34] ventures into the polyphonic domain and uses rule-based methods to extract a 3-level rhythmic annotation for MIDI input. Temperley and Sleator [35] use a preference-rule approach and dynamic programming to obtain the optimal parse. Hamanaka et al. [36] propose the Automatic Time-span Tree Analyzer (ATTA) for structural analysis of 8-bar monophonic scores. Temperley [37] use Bayesian reasoning to jointly analyze metrical, harmonic, and stream structures. Wojcik and Kostek [18] use rule-based methods to retrieve hypermetric rhythm from only the melody.




Machine learning models are also used for hierarchical structure analysis. Hamanaka et al. propose DeepGTTM [38, 39] which is a fully automatic analyzer that uses a neural network to predict the applicability of GTTM rules for each note, yielding a 5-level metrical structure for 8-bar monophonic scores.




There are some issues when applying previous works to large polyphonic MIDI databases. Most systems work only for monophonic music or music with limited polyphony. Also, they often work in a short context, usually up to 8 bars.








3 Methodology



3.1 Problem Setting



We first formally define the metrical structure prediction task for this paper. Assume we have a music score with  T  voices (or tracks, in the sense of MIDI files)  \mathbf{m}_{1},...,\mathbf{m}_{T} . We also have a list of pre-annotated downbeats  d_{1},...,d_{N}  for the music. The aim is to assign hierarchical metrical labels  l_{i}\in\{0,1,...,L\}  to each downbeat  d_{i}  where  L  is the total number of layers we want to build beyond measures. Each label serves as the level of the metrical boundary at  d_{i} .  l_{i}=l  means  d_{i}  serves as a metrical boundary of all levels for the first  l  levels beyond measures. Specially,  l_{i}=0  means  d_{i}  serves only as a measure boundary but not any metrical boundary beyond measures.




If we use GTTM’s metrical structure notation, we can use  (l_{i}+1)  dots to represent a metrical boundary level of  l_{i} . For the example in figure 1, the first 4 measures (excluding the pickup measure) would have labels  l_{1}=2,l_{2}=0,l_{3}=1,l_{4}=0 .




We can also introduce the following notations. 

Hypermeasures: A hypermeasure of level  l  is an interval between two downbeats  d_{i}  and  d_{j}  where  l_{i}\geq l,l_{j}\geq l  and  l_{k}<l  for all  k=i+1...j-1 . In other words, any  l_{k}\geq l  serves as a separator of a level- l  hypermeasure. Specially, level-0 hypermeasures are just measures. 

Hypermeters: A hypermeter is the generalization of meters by counting how many level- (l-1)  hypermeasures are in a level- l  hypermeasure. Since a binary structure is the most commonly used [19, 40], we assume a general hypermeter of 2 in all levels, with a few exceptions that cause binary irregularity.



 Refer to caption 
Figure 2: The architecture of the neural network.




3.2 Temporal Convolutional Network



Temporal Convolutional Networks (TCNs) have been proven an effective model for beat, downbeat, and tempo tracking [7, 41, 42]. We believe it is useful for general metrical structure analysis for its unique property we will mention below. We mainly reference [43] for the design of the TCN, but we made it non-causal similar to [7]. Each TCN block contains 8 sequential layers. The first 4 layers are a dilated convolutional layer with kernel size 3 and 256 channels, a batch normalization layer, a Rectified Linear Unit (ReLU) activation layer, and a dropout layer. The next 4 layers repeat this configuration. There is also a residual component that adds a linear transformation of the input to the block output, allowing shortcut connections.




Our model uses 6 TCN blocks sequentially. Each block multiplies the dilation by 2, starting from 1 at block 1, resulting in an exponentially growing context range for each layer. This allows the model to capture long-term context and more importantly, integrate prior knowledge about binary metrical structure into the network. The model input contains the piano roll and the onset roll of a track quantized into a 16th note level. Under a 4/4 meter, the dilations of the convolutional layers in each block are therefore 1/4 beat, 1/2 beat, 1 beat, 2 beats, 1 measure and 2 measures, respectively. This encourages the convolutional layers to capture more musically meaningful context for binary metrical structures.




For each track  \mathbf{m}_{t}  in a song, we first feed them into the TCN blocks to get the features for each time step, and then discard the time steps that do not correspond to any downbeat. We use linear layers to project the features into a metrical level prediction  \mathbf{h}^{(t)}_{i}  and a confidence score  \alpha^{(t)}_{i} . Each prediction  \mathbf{h}^{(t)}_{i}  is a vector of size  (L+1)  for the labels  0...L . The final prediction of  l_{i}  is the weighted average of all predictions  \mathbf{h}^{(t)}_{i}  on the same time step weighted by their confidence scores:




	
 a^{(t)}_{i}:=\exp{\alpha^{(t)}_{i}}\big/\sum_{t^{\prime}}{\exp{\alpha^{(t^{\prime})}_{i}}} 	
	
(1)	





	
 \mathbf{p}_{i}:=\sum_{t}a^{(t)}_{i}\textrm{Softmax}(\mathbf{h}^{(t)}_{i}) 	
	
(2)	







3.3 Conditional Random Fields



Conditional Random Fields (CRFs) have been widely used in downbeat tracking [44, 10] to enforce the regularity of the decoded downbeat patterns. Inspired by this, we also use a structured prediction method for decoding. The major differences are that this model needs to predict a hierarchy of  L=4  layers of metrical structures jointly.




The state space of hierarchical metrical structure can be complex and ambiguous. To make it simple, we restrict our model to accept a hypermeter of 1, 2 or 3 on any level. In the sense of transformational grammar, a level- l  hypermeter of 1 can be constructed by deleting some level- (l-1)  hypermeasures from a deep structure with binary regularity, and a hypermeter of 3 can be constructed by inserting some level- (l-1)  hypermeasures (see figure 3 for an example). A hypermeter of 4 or more is not allowed and needs to be decomposed into multiple metrical levels (e.g.,  4=2+2 ).




Figure 3: Examples of the CRF hidden variables  z_{i}  (shown as a  L -digit number  z_{i}^{(1)}...z_{i}^{(L)} ) and the corresponding metrical boundary levels  l_{i}  when  L=4 . (a) Binary regularity is satisfied. (b) A level- 1  hypermeasure is deleted from (a). (c) A level- 1  hypermeasure is inserted into (a). Both (b) and (c) are examples of binary irregularity.


We design the linear CRF with a joint state space  z_{i}=(z_{i}^{(1)},...,z_{i}^{(L)})  where each  z_{i}^{(l)}\in\{0,1,2\}  corresponds to the current hypermeasure position at level  l , i.e., the number of complete level- (l-1)  hypermeasures in this level- l  hypermeasure up to the current time step. It can be seen as a generalization of the beat position in [10]. A state  z_{i}^{(1...l)}=0\wedge z_{i}^{(l+1)}\neq 0  denotes a metrical boundary level  l_{i}=l . Specially, the highest-level metrical boundary
 l_{i}=L  is associated and only associated with the state  (0,...,0) , and the lowest-level metrical boundary  l_{i}=0  is associated with any  z_{i}  where  z_{i}^{(1)}\neq 0 . See figure 3 for some concrete examples.




We manually design the transition potential function to encode the belief of binary regularity on each level. We define the transition potential matrix of a single level as




	
 \mathbf{A}^{(l)}=\begin{bmatrix}\exp{\big(-w_{\mathrm{del}}^{(l)}\big)}&1&0\\
1&0&\exp{\big(-w_{\mathrm{ins}}^{(l)}\big)}\\
1&0&0\end{bmatrix} 	
	
(3)	


where  A^{(l)}_{ij}  denotes the potential of transition from hypermeasure position  i  to position  j  on level  l .  w_{\mathrm{del}}^{(l)}>0,w_{\mathrm{ins}}^{(l)}>0  are hyperparameters that controls the penalt
  - rev_ev_1494f4fc395ab08a58815145 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [16000, 24000): y of a level- l  hypermeasure deletion and insertion respectively. Intuitively, an alternating state sequence like  0,1,0,1  on a single level satisfies binary regularity and will not be penalized. Binary irregularity by inserting (e.g.,  0,1,2,0,1 ) or deleting (e.g.,  0,0,1 ) states are penalized.




In a hierarchical metrical transition to a level- l  metrical boundary, the hypermeasure positions of level  1...(l+1)  are updated, and the ones above level- (l+1)  keep the same. Therefore, the joint transition potential is defined as




	
 \phi(z_{i-1},z_{i})=\prod_{l=1}^{L}\left\{\begin{matrix}A_{z_{i-1}^{(l)}z_{i}^{(l)}}&l\leq l_{i}+1\\
\mathbb{I}[z_{i-1}^{(l)}=z_{i}^{(l)}]&l>l_{i}+1\end{matrix}\right. 	
	
(4)	


where  l_{i}  denotes the corresponding metrical boundary level of  z_{i} , and  \mathbb{I}[b]  is the indicator function that returns  1  if  b  is true and  0  if  b  is false.




The emission potential function is designed as  \psi(z_{i},\mathbf{p}_{i})=p_{il_{i}}  where  p_{il_{i}}  is the  l_{i} -th entry of  \mathbf{p}_{i} . We use Viterbi decoding to decode the optimal hidden states  z_{1..d}  given the observations  \mathbf{p}_{1...N} :




	
 \mathbf{\hat{z}}=\arg\max_{\mathbf{z}}\psi(z_{1},\mathbf{p}_{1})\prod_{i=2}^{N}\phi(z_{i-1},z_{i})\psi(z_{i},\mathbf{p}_{i}) 	
	
(5)	









4 Experiments



4.1 Datasets



The main dataset we use in model training and evaluation is the RWC-POP dataset. It contains 100 songs with aligned MIDI files. The MIDI files have beat and downbeat annotations that are mostly correct22
              2
              
              
              
            2 out of 70 songs have minor beat/downbeat annotation issues.. We manually annotated the 4-layer song-level metrical structure for 70 songs. We use 50 songs for training, 10 for validation, and 10 for testing. We acknowledge the ambiguity in data annotation which potentially causes bias by annotator subjectivity [45], so we publicized the annotation data and methods to facilitate discussion and future research.




All samples are quantized into 16th-note units. The binary piano roll and onset roll are extracted for each track. During training, a random 512-unit (32 measures) segment is chosen from each song, resulting in a  512\times 256  feature matrix (128 MIDI pitches for piano roll and 128 MIDI pitches for onset roll) for each track.
To prevent overfitting, we perform label-preserving data augmentation including random pitch shift augmentation of -12 to +12 semitones and a microtiming shift up to an 8th note on the training set. The drum track does not use pitch shift augmentation and does not share the same parameter with pitched instruments for the first convolutional layer.






4.2 Model Training



For model training, we use a mini-batch of 16. We use the Adam optimizer [46] on the cross-entropy classification loss with a learning rate 0.0001 for 100 epochs. In one epoch, we go through each augmented version of each song for 5 times. For each song, we randomly select 2 tracks and try to predict the song-level metrical structure given the weighted average of their predictions. We also apply dropout with a probability 0.5 after each convolutional layer to further suppress overfitting.






4.3 Baseline Models



While there are some existing rule-based hierarchical metrical structure analyzers [47, 32, 39] in previous works, they mostly focus on low-level (e.g., beat & downbeat) boundary features like note transitions, durations and local rhythmic patterns. Those features are not effective enough for metrical structures above the measure level. We here build our baseline model using the methodology from [48]. For each metrical level, we calculate the similarity matrix of piano rolls on different granularity and estimate their novelty score as observations. We use a CRF decoder as mentioned above with a different set of hyper-parameters tuned for the baseline model.




To assess the necessity of introducing metrical irregularity, We also introduce another hypothetical baseline model called the oracle model. The oracle model is not allowed to predict any hypermeter changes (i.e., it always assumes binary regularity) but it always performs the best possible prediction (i.e., maximal F1 score) for each level. This hypothetical model serves as an upper bound for any model that does not allow binary irregularity.



 Refer to caption 
Figure 4: A case study with song RWC-POP No. 008 from the test split. The song is multi-track but we only show the main melody here. The metrical structure of the song does not satisfy binary regularity because of the 2-bar extensions in the pre-chorus (marked by a dashed blue box), causing hypermeter changes. The prediction of the proposed method aligns well with the reference. The errors in the rule-based prediction are marked in red (better viewed in color).




4.4 Results



Table 1 shows the performance of each model on the test split of RWC-POP songs. To perform a more systematic evaluation, we also created two difficult versions of each test song: (1) no drums: the drum track(s) are removed from the original song and each model is required to predict the same metrical structure without referring to any drum clues; (2) mel. only: all tracks except the melody track are removed. Each model is required to predict the structure by purely referring to the main melody track.







Model	
Level 1	
Level 2	
Level 3	
Level 4	




Proposed	



0.9848	


 \pm 0.0215	

	



0.9559	


 \pm 0.0386	

	



0.8880	


 \pm 0.0889	

	



0.6849	


 \pm 0.1900	

	





Proposed	


w/o CRF	

	



0.9338	


 \pm 0.0390	

	



0.8528	


 \pm 0.0937	

	



0.7971	


 \pm 0.1276	

	



0.6646	


 \pm 0.0844	

	


Rule	



0.9228	


 \pm 0.0698	

	



0.8425	


 \pm 0.1195	

	



0.7485	


 \pm 0.1536	

	



0.5185	


 \pm 0.2656	

	


Oracle	



0.9427	


 \pm 0.1120	

	



0.7782	


 \pm 0.2076	

	



0.5188	


 \pm 0.1751	

	



0.4225	


 \pm 0.1234	

	





Proposed	


(no drums)	

	



0.9868	


 \pm 0.0174	

	



0.9519	


 \pm 0.0346	

	



0.8803	


 \pm 0.1023	

	



0.6611	


 \pm 0.2170	

	





Rule	


(no drums)	

	



0.9312	


 \pm 0.0660	

	



0.8107	


 \pm 0.1568	

	



0.7055	


 \pm 0.2008	

	



0.4823	


 \pm 0.2239	

	





Proposed	


(mel. only)	

	



0.7413	


 \pm 0.2139	

	



0.6253	


 \pm 0.2448	

	



0.5551	


 \pm 0.2536	

	



0.3808	


 \pm 0.2399	

	





Rule	


(mel. only)	

	



0.6606	


 \pm 0.1451	

	



0.4395	


 \pm 0.1522	

	



0.3142	


 \pm 0.1211	

	



0.1863	


 \pm 0.1310	

	



Table 1: Evaluated F1 scores on the test split of the RWC-POP dataset. 


From the results, we can see that our proposed model performs better than the rule-based counterpart on all metrical levels. Since most test songs have more than 10 MIDI tracks, they provide sufficient metrical hints to both the proposed model and the rule-based model even if the drum track is removed. When we only have the melody track, both the proposed model and the rule-based model’s performances are not satisfactory even on the first level beyond measure. Still, the data-driven approach shows improved performance compared to the rule-based system.




We observe that the proposed model is better at capturing irregular metrical structures than the rule-based approach. Figure 4 shows a cherry-picked example where binary irregularity can be found. Both the proposed model and the rule-based baseline can detect such irregularity but only the proposed model correctly tells the exact position of the hypermetrical change.




There is also a tendency for the performance to drop rapidly from lower to higher levels. We believe there are 2 main reasons. First, the higher levels have fewer positive samples, making it hard for the model to learn its semantic characteristics. Second, metrical structures on higher levels are often more ambiguous than lower ones even for human listeners. Sometimes, the highest level (level 4) needs 
  - rev_ev_1eacd6daf860a5fc0001fe64 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [24000, 32000): to decide how to group parts together (e.g., verse + pre-chorus or pre-chorus + chorus). Different decisions are sometimes all acceptable.




4.4.1 Out of Distribution Evaluation



We also want to know whether the proposed model can be applied to MIDI files with very different orchestration setups. Such experiments are hard to perform because of the lack of ground truth annotations. We here perform a small-scale experiment on the POP909 [49] dataset. We select the first 5 songs in the dataset ordered by index and manually annotate the metrical structure33
                3
                
                
                
              We are aware that POP909’s downbeat annotations are sometimes inaccurate and we manually fixed them.. POP909 is a dataset of Chinese pop songs rearranged for piano performance. Each song only has 3 tracks, i.e., a vocal track and two piano tracks, making it harder compared to RWC-POP. The results are shown in table 2.




From the results, we can see the performance degrades even when all 3 tracks are present. By case inspection, we find that the proposed model has generally satisfactory performance on 3 out of 5 songs on lower layers. However, there is one complex song44
                4
                
                
                
              POP909 No. 005: I Believe by Van Fan. with multiple metrical and hypermeter changes that make all the approaches fail. Also, due to the lack of rhythmic clues (e.g., drums), a deeper understanding of the syntax and semantics of melody and chords might be required to perform musically meaningful segmentation, which we assume our model can hardly acquire on a small training set of 50 pop songs.







Model	
Level 1	
Level 2	
Level 3	
Level 4	




Proposed	



0.9084	


 \pm 0.0896	

	



0.8742	


 \pm 0.1101	

	



0.6470	


 \pm 0.2174	

	



0.4930	


 \pm 0.3132	

	


Rule	



0.6818	


 \pm 0.1855	

	



0.6625	


 \pm 0.1550	

	



0.5163	


 \pm 0.1195	

	



0.3446	


 \pm 0.1856	

	


Oracle	



0.8527	


 \pm 0.1735	

	



0.7348	


 \pm 0.2763	

	



0.5883	


 \pm 0.2493	

	



0.5767	


 \pm 0.2474	

	





Proposed	


(mel. only)	

	



0.6742	


 \pm 0.2962	

	



0.6542	


 \pm 0.2737	

	



0.5685	


 \pm 0.2403	

	



0.4797	


 \pm 0.2053	

	





Rule	


(mel. only)	

	



0.6062	


 \pm 0.1034	

	



0.3933	


 \pm 0.0275	

	



0.2642	


 \pm 0.0546	

	



0.1551	


 \pm 0.0305	

	



Table 2: Evaluated F1 scores on the first 5 songs in the POP909 dataset. Mel. only denotes that the melody track is used. Otherwise, all 3 tracks (melody, bridge and piano) are used.






4.5 Confidence Score Analysis



To perform a statistical analysis of the model behavior and provide a musicological view of the model prediction, we perform model inferences on a large selection of the Lakh MIDI dataset [50]. To ensure enough accuracy of model prediction, we only select a part of the Lakh MIDI dataset that has a similar orchestration compared to RWC-POP. We filter the MIDI files according to the following criteria: (1) it contains at least 6 MIDI tracks, including 1 drum track and 1 track whose name contains strings "melody" or "vocal"; (2) if multiple MIDI files’ identified audio sources are the same, at most one MIDI file is kept. A filtered dataset of 3,739 MIDI files is collected.




We here evaluate the relevance of instruments and the model’s predicted confidence score. Notice that the instrument program number is not a part of the model input, so the only difference comes from the rhythmic properties of their scores. We collect the unnormalized confidence scores  \alpha^{(t)}  for each track  \mathbf{m}_{t}  of different instruments, and calculate their means and standard derivations. Specially, we regard all melody tracks (identified by their names) as a new instrument and ignore its original MIDI program number. Also, we remove all tracks with too many measure-level rests (more than 1/3 of the whole song) since they trivially result in low confidence scores.




Table 3 shows the results of confidence score analysis. We can see that drums are the strongest clue for metrical structures. The melody track and many melodic instruments (e.g., guitars) also serve as useful clues. On the other hand, instruments that produce slow accompaniments (e.g., string ensemble and pads) are less preferred.







Track/Instrument	
Confidence	




Melody	
1.78  \pm  1.22	


Drum	
3.61  \pm  2.58	


Acoustic Grand Piano	
0.35  \pm  1.69	


Electric Guitar (jazz)	
0.75  \pm  1.55	


Acoustic Bass	
0.33  \pm  1.66	


String Ensemble	
0.11 \pm  1.70	


Pad (warm)	
-0.86  \pm  1.78	



Table 3: A selected view of the means and standard derivations of the confidence score for different tracks/instruments. The melody track is identified by its name instead of the MIDI instrument. The drum track is identified by its MIDI channel number (No. 10).


4.5.1 Drum Track Analysis



As another experiment of musicological analysis, we perform an experiment on the relation between drum notes and the metrical structure level. For simplicity, we only collect samples that a certain drum event happens exactly on the downbeat, and we collect the corresponding metrical boundary level of that downbeat. The results are shown in Table 4. While the occurrence of many drum events does not significantly change the distribution of the metrical boundary level, the crash cymbal and splash cymbal are certainly useful clues to a high-level metrical boundary. This aligns with people’s perception of them since these cymbals are usually associated with a strong burst of energy, serving as an important rhythmic hint.







Drums (%)	
L-0	
L-1	
L-2	
L-3	
L-4	




Any	
50.00	
24.71	
12.06	
6.21	
7.02	


Bass Drum	
48.66	
25.10	
12.46	
6.47	
7.30	


Acoustic Snare	
52.27	
23.28	
11.19	
6.27	
7.00	


Closed Hi Hat	
51.32	
25.14	
11.91	
5.54	
6.11	


Open Hi Hat	
51.90	
25.07	
11.33	
5.38	
6.32	


Crash Cymbal	
20.97	
19.13	
18.58	
18.94	
22.38	


Ride Cymbal	
51.41	
25.03	
11.57	
5.61	
6.39	


Splash Cymbal	
34.80	
22.30	
16.00	
12.90	
14.01	



Table 4: A selected view of the frequency of different drum instruments (on a downbeat) associated with different levels of metrical boundaries. L- n  means level- n  metrical boundary.








5 Conclusion and Future Work



In this paper, we propose a data-driven approach for hierarchical metrical structure analysis of symbolic music. Our model adopts a TCN-CRF architecture and accepts an arbitrary number of voices as input. Experiments on MIDI datasets show that our model performs better than rule-based methods under different orchestration settings.




The model performance is still not satisfactory, especially for high-level metrical structures and music with very different orchestration. We assume the performance would be better if more data were annotated, but there are also other possible directions for data-driven methods. First, self-supervised or semi-supervised methods might be a helpful complement to the lack of labeled datasets. For example, a consistency loss can be used to evaluate the prediction between different voices in the same music piece. Different data augmentation strategies might also be helpful. Second, it might be useful to utilize datasets of related tasks (e.g., section labels) as a source of weak supervision. Related tasks can also be used for multi-task learning.




Other potential future works include improving the automatic analysis system of other hierarchical structures, e.g., the grouping structures. The application of hierarchical structure analysis in the audio domain is also worth exploring.






References



      
[1]

N. C. Maddage, C. Xu, M. S. Kankanhalli, and X. Shao, “Content-based music
structure analysis with applications to music semantics understanding,” in
Proceedings of the 12th annual ACM international conference on
Multimedia, 2004, pp. 112–119.



      
[2]

D. P. Ellis and G. E. Poliner, “Identifying ‘cover 
  - rev_ev_84ce53c7cf49952c46367399 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [32000, 40000): songs’ with chroma features
and dynamic programming beat tracking,” in 2007 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP), vol. 4,
2007, pp. IV–1429–IV–1432.



      
[3]

S. Dieleman, A. van den Oord, and K. Simonyan, “The challenge of realistic
music generation: modelling raw audio at scale,” Advances in Neural
Information Processing Systems, vol. 31, 2018.



      
[4]

S. Lattner, M. Grachten, and G. Widmer, “Imposing higher-level structure in
polyphonic music generation using convolutional restricted boltzmann machines
and constraints,” Journal of Creative Music Systems, vol. 2, pp.
1–31, 2018.



      
[5]

D. P. Ellis, “Beat tracking by dynamic programming,” Journal of New
Music Research, vol. 36, no. 1, pp. 51–60, 2007.



      
[6]

S. Dixon, “Evaluation of the audio beat tracking system beatroot,”
Journal of New Music Research, vol. 36, no. 1, pp. 39–50, 2007.



      
[7]

E. MatthewDavies and S. Böck, “Temporal convolutional networks for musical
audio beat tracking,” in 2019 27th European Signal Processing
Conference (EUSIPCO). IEEE, 2019, pp.
1–5.



      
[8]

F. Krebs, A. Holzapfel, A. T. Cemgil, and G. Widmer, “Inferring metrical
structure in music using particle filters,” IEEE/ACM Transactions on
Audio, Speech, and Language Processing, vol. 23, no. 5, pp. 817–827, 2015.



      
[9]

S. Durand, J. P. Bello, B. David, and G. Richard, “Robust downbeat tracking
using an ensemble of convolutional networks,” IEEE/ACM Transactions on
Audio, Speech, and Language Processing, vol. 25, no. 1, pp. 76–89, 2016.



      
[10]

M. Fuentes, B. McFee, H. C. Crayencour, S. Essid, and J. P. Bello, “A music
structure informed downbeat tracking system using skip-chain conditional
random fields and deep learning,” in 2019 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP). IEEE, 2019, pp. 481–485.



      
[11]

F. Gouyon and S. Dixon, “A review of automatic rhythm description systems,”
Computer music journal, vol. 29, no. 1, pp. 34–54, 2005.



      
[12]

T. Grill and J. Schlüter, “Music boundary detection using neural networks
on combined features and two-level annotations.” in Proceedings of the
16th International Society for Music Information Retrieval Conference
(ISMIR), 2015, pp. 531–537.



      
[13]

B. McFee and D. Ellis, “Analyzing song structure with spectral clustering.”
in Proceedings of the 15th International Society for Music Information
Retrieval Conference (ISMIR). Citeseer, 2014, pp. 405–410.



      
[14]

J. Salamon, O. Nieto, and N. J. Bryan, “Deep embeddings and section fusion
improve music segmentation,” in Proceedings of the 22th International
Society for Music Information Retrieval Conference (ISMIR), 2021.



      
[15]

M. C. McCallum, “Unsupervised learning of deep features for music
segmentation,” in 2019 IEEE International Conference on Acoustics,
Speech and Signal Processing (ICASSP). IEEE, 2019, pp. 346–350.



      
[16]

F. Lerdahl and R. S. Jackendoff, A Generative Theory of Tonal Music,
reissue, with a new preface. MIT
press, 1996.



      
[17]

J. M. Robins, “Phrase structure, hypermeter, and closure in popular music,”
Ph.D. dissertation, The Florida State University, 2017.



      
[18]

J. Wojcik and B. Kostek, “Representations of music in ranking rhythmic
hypotheses,” in Advances in Music Information Retrieval. Springer, 2010, pp. 39–64.



      
[19]

D. Temperley, “Hypermetrical transitions,” Music Theory Spectrum,
vol. 30, no. 2, pp. 305–325, 2008.



      
[20]

B. Kostek, J. Wojcik, and P. Szczuko, “Searching for metric structure of
musical files,” in International Conference on Rough Sets and
Intelligent Systems Paradigms. Springer, 2007, pp. 774–783.



      
[21]

Y.-C. Chuang and L. Su, “Beat and downbeat tracking of symbolic music data
using deep recurrent neural networks,” in 2020 Asia-Pacific Signal and
Information Processing Association Annual Summit and Conference (APSIPA
ASC). IEEE, 2020, pp. 346–352.



      
[22]

B. Meudic, “Automatic meter extraction from MIDI files,” in
Journées d’Informatique Musicale, Marseille, France, Jun. 2002,
pp. 1–1.



      
[23]

J. C. Brown, “Determination of the meter of musical scores by
autocorrelation,” The Journal of the Acoustical Society of America,
vol. 94, no. 4, pp. 1953–1957, 1993.



      
[24]

D. Eck and N. Casagrande, “Finding meter in music using an autocorrelation
phase matrix and shannon entropy.” in Proceedings of the 6th
International Conference on Music Information Retrieval (ISMIR), 2005, pp.
504–509.



      
[25]

W. B. De Haas and A. Volk, “Meter detection in symbolic music using inner
metric analysis,” in Proceedings of the 17th International Society for
Music Information Retrieval Conference (ISMIR), 2016, p. 441.



      
[26]

C. J. Tralie and B. McFee, “Enhanced hierarchical music structure annotations
via feature level similarity fusion,” in 2019 IEEE International
Conference on Acoustics, Speech and Signal Processing (ICASSP). IEEE, 2019, pp. 201–205.



      
[27]

K. Ullrich, J. Schlüter, and T. Grill, “Boundary detection in music
structure analysis using convolutional neural networks.” in
Proceedings of the 15th International Society for Music Information
Retrieval Conference (ISMIR), 2014, pp. 417–422.



      
[28]

R. B. Dannenberg and M. Goto, “Music structure analysis from acoustic
signals,” in Handbook of signal processing in acoustics. Springer, 2008, pp. 305–331.



      
[29]

J. Paulus, M. Müller, and A. Klapuri, “State of the art report:
Audio-based music structure analysis.” in Proceedings of the 11st
International Society for Music Information Retrieval Conference
(ISMIR). Utrecht, 2010, pp. 625–636.



      
[30]

S. Werf and P. Hendriks, “A constraint-based approach to grouping in language
and music,” in Proceedings of the Conference on Interdisciplinary
Musicology. Department of Musicology,
University of Graz, 2004.



      
[31]

S. Dai, H. Zhang, and R. B. Dannenberg, “Automatic analysis and influence of
hierarchical structure on melody, rhythm and harmony in popular music,”
arXiv preprint arXiv:2010.07518, 2020.



      
[32]

J. A. Jones, B. O. Miller, and D. L. Scarborough, “A rule-based expert system
for music perception,” Behavior Research Methods, Instruments, &
Computers, vol. 20, no. 2, pp. 255–262, 1988.



      
[33]

D.-J. Povel, “A theoretical framework for rhythm perception,”
Psychological research, vol. 45, no. 4, pp. 315–337, 1984.



      
[34]

D. F. Rosenthal, “Machine rhythm–computer emulation of human rhythm
perception,” Ph.D. dissertation, Massachusetts Institute of Technology,
1992.



      
[35]

D. Temperley and D. Sleator, “Modeling meter and harmony: A preference-rule
approach,” Computer Music Journal, vol. 23, no. 1, pp. 10–27, 1999.



      
[36]

M. Hamanaka, K. Hirata, and S. Tojo, “Implementing “a generative theory of
tonal music,” Journal of New Music Research, vol. 35, no. 4, pp.
249–277, 2006.



      
[37]

D. Temperley, “A unified probabilistic model for polyphonic music analysis,”
Journal of New Music Research, vol. 38, no. 1, pp. 3–18, 2009.



      
[38]

M. Hamanaka, K. Hirata, and S. Tojo, “deepgttm-i&ii: Local boundary and
metrical structure analyzer based on deep learning technique,” in
International Symposium on Computer Music Multidisciplinary
Research. Springer, 2016, pp. 3–21.



      
[39]

——, “deepgttm-iii: simultaneous learning of grouping and metrical
structures,” in the 13th International Symposium on Computer Music
Multidisciplinary Research (CMMR2017), 2017, pp. 161–172.



      
[40]

M. Rohrmeier, “Towards a formalization of musical rhythm,” in
Proceedings of the 19th International Society for Music Information
Retrieval Conference (ISMIR), 2020, pp. 621–629.



      
[41]

S. Böck, M. E. Davies, and P. Knees, “Multi-task learning of tempo and
beat: Learning one to improve the other.” in Proceedings of the 20th
International Society for Music Informat
  - rev_ev_8b48d60da81debf594621ba5 · wrk_7263dbdd6f6f747b6b74da34 · parsed_ca560b76f8d9e7f8706c4408 [40000, 41871): ion Retrieval Conference (ISMIR),
2019, pp. 486–493.



      
[42]

S. Böck and M. E. Davies, “Deconstruct, analyse, reconstruct: How to
improve tempo, beat, and downbeat estimation,” in Proceedings of the
21st International Society for Music Information Retrieval Conference
(ISMIR), 2020, pp. 12–16.



      
[43]

S. Bai, J. Z. Kolter, and V. Koltun, “An empirical evaluation of generic
convolutional and recurrent networks for sequence modeling,” arXiv
preprint arXiv:1803.01271, 2018.



      
[44]

S. Durand and S. Essid, “Downbeat detection with conditional random fields and
deep learned features.” in Proceedings of the 17th International
Society for Music Information Retrieval Conference (ISMIR), 2016, pp.
386–392.



      
[45]

H. V. Koops, W. B. de Haas, J. Bransen, and A. Volk, “Chord label
personalization through deep learning of integrated harmonic interval-based
representations,” arXiv preprint arXiv:1706.09552, 2017.



      
[46]

D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,”
arXiv preprint arXiv:1412.6980, 2014.



      
[47]

S. Tojo, K. Hirata, and M. Hamanaka, “Computational reconstruction of
cognitive music theory,” New Generation Computing, vol. 31, no. 2,
pp. 89–113, 2013.



      
[48]

J. Serrà, M. Müller, P. Grosche, and J. L. Arcos, “Unsupervised
detection of music boundaries by time series structure features,” in
AAAI, 2012.



      
[49]

Z. Wang, K. Chen, J. Jiang, Y. Zhang, M. Xu, S. Dai, and G. Xia, “POP909: A
pop-song dataset for music arrangement generation,” in Proceedings
of the 21st International Society for Music Information Retrieval Conference
(ISMIR). Montreal, Canada: ISMIR,
Oct. 2020, pp. 38–45.



      
[50]

C. Raffel, “Learning-based methods for comparing
sequences, with applications to audio-to-midi alignment and matching,”
Ph.D. dissertation, 2016.



    








  - rev_ev_a1a6ed09bf612faf2311a993 · wrk_9312226b4682a3e5e839f473 · parsed_b322dc0c36889f0a0ca62780 [0, 8000): 
STRUCTURE-INFORMED POSITIONAL ENCODING FOR MUSIC GENERATION



Manvi Agarwal

  
Changhong Wang

  
Gaël Richard
††thanks: This work was funded by the European Union (ERC, HI-Audio, 101052978). Views and opinions expressed are however those of the author(s) only and do not necessarily reflect those of the European Union or the European Research Council. Neither the European Union nor the granting authority can be held responsible for them. This work was also executed with the help of HPC resources from GENCI–IDRIS (Grant 2022-AD011013986).

Code, corrected alignments and audio samples can be found on our companion website at bit.ly/structurepe


Abstract

    
Music generated by deep learning methods often suffers from a lack of coherence and long-term organization. Yet, multi-scale hierarchical structure is a distinctive feature of music signals. To leverage this information, we propose a structure-informed positional encoding framework for music generation with Transformers. We design three variants in terms of absolute, relative and non-stationary positional information. We comprehensively test them on two symbolic music generation tasks: next-timestep prediction and accompaniment generation.
As a comparison, we choose multiple baselines from the literature and demonstrate the merits of our methods using several musically-motivated evaluation metrics.
In particular, our methods improve the melodic and structural consistency of the generated pieces.

  



Index Terms: 
symbolic music generation, Transformers, music structure, positional encoding


††address: LTCI, Télécom Paris, Institut Polytechnique de Paris, France

1 Introduction



Music generation using deep learning is seeing growing interest due to not only its commercial opportunities but also the challenges of recreating creativity with machines.
Recent improvements in data-driven music generation systems have been influenced by advances in Natural Language Processing (NLP) [1], such as the use of Transformers [2] and tokenization for converting music into symbolic sequences, typically in MIDI or MIDI-inspired formats [3, 4].
Despite these advances, symbolic music generated by Transformers lacks the rich, multi-scale structures that are a characteristic feature of real music [5, 6]. In addition to their role in the enjoyment of music, such structural qualities can guide music generation by expressing knowledge about the data domain.




Previous works have hinted at the efficacy of incorporating knowledge about musical structure into data-driven models. Symbolic representations, such as REMI [3], compound word tokens [7] and MuMIDI [4] expand the event vocabulary with tokens for musical structures, such as chord and beat.
However, this obfuscates the representation of syntax or structure with that of semantics or content and causes sequence length and vocabulary size to grow.
Vocabulary choice is a complex issue [8, 9] and increasing vocabulary size compromises the expressivity of multi-layered, deep models [10].




Instead, many works use the Positional Encoding (PE) module as a candidate for inserting musically-informed priors into Transformers. However, they rely on structural cues that are trivially inferred from the input. PopMAG uses bar and position [4], SymphonyNet uses note order, measure order and track ID [11] and RIPO attention uses relative pitch and onset information [12]. This leaves space to improve how structural knowledge is encoded and represented by PE.




In this paper, we explore whether providing hierarchical, musically-aware structural information, obtained non-trivially from the input by signal processing methods or human-provided annotations, to the PE module can be beneficial for Transformers for music generation.




First, we present a novel, structure-informed positional encoding framework called StructurePE. It comes in three flavours: Structure Absolute Positional Encoding (S-APE), Structure Relative Positional Encoding (S-RPE) and Structure Relative Positional Encoding with a nonstationary kernel (NS-RPE). Evaluating these variants on next-timestep prediction and accompaniment generation, we demonstrate that our methods outperform the baselines on music-focused metrics.




Second, to obtain high-quality annotations, we correct the alignment between structural labels and songs in the POP909 dataset [13], providing this via the companion website.




Third, drawing on previous work from NLP, we use Transformers without Positional Encoding (NoPE) as a baseline. We show that, though NoPE is often left out as a baseline for music generation, it is at par with other baselines on both tasks. We argue that NoPE should be included in future work on music generation.






2 Methods



2.1 Input Representation



We use a binary pianoroll representation for the input, using a resolution of 16 timesteps for one quarter note. A pianoroll is  \mathbf{X}\in\mathbb{B}^{(n_{\text{tracks}}\times 128)\times n_{\text{time}}},\mathbb{B}=\{0,1\} .
Every pianoroll column  \mathbf{x}_{t},t\in\{1,...,n_{\text{time}}\} , is associated with multiple levels of structural labels that describe the broader context of the pitches of that column. For example,  \mathbf{x}_{t}  might be part of a melody, a chord and a phrase.






2.2 Positional Encoding



Without PE, Transformers are invariant to the order of the input [2]. PE gives the model information about what content in the sequence occurs in what position. Positional information is injected into the model with two techniques: Absolute Positional Encoding (APE) and Relative Positional Encoding (RPE). As shown in Fig. 1, in APE, positional information is added to the input before it enters the Transformer. Each timestep  t  in the sequence is mapped to a positional index  i_{t} , which is embedded as a vector using  p_{\text{APE}}(\cdot) . Typically, the former is  i_{t}=f(t)=t  and the latter is a sinusoidal embedding function [2]. In RPE, positional information is injected directly into the attention matrix. Each pair of timesteps  (t,t^{\prime})  is mapped to a value that represents the relationship between them. Usually, RPE uses  f(t,t^{\prime})=t-t^{\prime} . Similar to APE, RPE uses an embedding function  p_{\text{RPE}}(\cdot)  on  f(t,t^{\prime})  [14].






2.3 Structure-informed Positional Encoding



For StructurePE, we map each timestep  t  to its structural vector  \textbf{i}_{t}=[i_{t}^{s}]  where  s\in S=\{\texttt{tempo},\texttt{ section},\texttt{ chord},\\
\texttt{mpitch}\} .
This gives us a multi-dimensional, hierarchical positional vector, each of whose elements correspond to different aspects of musical structure. We propose three variants of StructurePE.




StructureAPE (S-APE)   Following the APE method [2], we use an embedding function to map each  i_{t}^{s}  to a vector and add these vectors to the input:







	
 \text{input}_{t}=\textbf{x}_{t}+\sum_{s\in S}p_{\text{APE}}(i_{t}^{s}) 	
	
(1)	


We experimented with two embedding functions  p_{\text{APE}}(\cdot)  : a learnable embedding (L S-APE), and a sinusoidal embedding (S S-APE) [12].




StructureRPE (S-RPE)   We take the RPE approach [14] and use the relative distance between  i_{t}^{s}  and  i_{t^{\prime}}^{s}  for all timesteps  t,t^{\prime} . The distances are embedded as vectors and incorporated directly into the attention matrix as follows:







	
 z_{t,t^{\prime}}=\textbf{q}_{t}\textbf{k}_{t^{\prime}}^{T}+\sum_{s\in S}\textbf{q}_{t}p_{\text{RPE}}(i_{t}^{s}-i_{t^{\prime}}^{s})^{T} 	
	
(2)	


where  \textbf{q}_{t}  is the query and  \textbf{k}_{t^{\prime}}  is the key.
Similar to S-APE, we have two choices for the embedding function  p_{\text{RPE}}(\cdot) , giving us L S-RPE and S S-RPE.



 Refer to caption 
Figure 1: Illustrative schematic of PEs - both baselines (NoPE, APE and RPE) and ours (rest) - and their use in Transformers. See Sections 2.2 and 2.3 for details.


Nonstationary StructureRPE (NS-RPE)   Following a line of work tha
  - rev_ev_98cb6304ea7be2a99f1a5dc4 · wrk_9312226b4682a3e5e839f473 · parsed_b322dc0c36889f0a0ca62780 [8000, 16000): t identifies the attention mechanism as a kernel [15], the standard RPE formulation, which is also used by S-RPE, can be interpreted as implementing a stationary kernel [16, 17]. S-RPE is stationary with respect to both time  t  and the structural positional indices  i_{t}^{s} .




While the kernel formulation was introduced to reduce the complexity of the attention calculation, we can gain representational power by considering the broader category of nonstationary kernels. Nonstationary kernels can express rich relationships between positions and do not depend solely on the lag between them [18]. We add a kernel  \kappa_{\varphi}(t,t^{\prime})  to Eq. 2 to introduce nonstationarity with respect to time at a chosen structural level  \varphi\in S .  \kappa_{\varphi}(t,t^{\prime})  gives the model information about where in the sequence the lag  t-t^{\prime}  occurs, creating an input-dependent kernel that is not invariant to translation.




	
 z_{t,t^{\prime}}=\textbf{q}_{t}\textbf{k}_{t^{\prime}}^{T}+\sum_{s\in S}\textbf{q}_{t}p_{\text{RPE}}(i_{t}^{s}-i_{t^{\prime}}^{s})^{T}+\textbf{q}_{t}\kappa_{\varphi}(t,t^{\prime})^{T} 	
	
(3)	








	
 \kappa_{\varphi}(t,t^{\prime})=\begin{cases}p_{\text{RPE}}(t-t^{\prime})+p_{\text{RPE}}(t)&\text{if $i_{t}^{\varphi}=i_{t^{\prime}}^{\varphi}$}\\
0&\text{otherwise}\end{cases} 	
	
(4)	





To reduce computation, we only consider those pairs  (t,t^{\prime})  which have the same structural label within the category  \varphi  (e.g., they are labelled with the same chord or same phrase). This choice is informed by our intuition that temporal relationships within the same structure should remain identical regardless of where in the sequence the structure occurs.



 Refer to caption 
Figure 2: Comparison of self-similarity matrices from music generated by baselines (columns 2 and 3) and our methods (columns 4 and 5). Best viewed in colour.






3 Experiments



3.1 Task setup



We select two conditional music generation tasks:




Next-timestep prediction   Given input  \{\mathbf{x}_{1},...,\mathbf{x}_{L}\} , where  \mathbf{x}_{t}\in\mathbb{B}^{(n_{\text{tracks}}\times 128)}  is a column of the pianoroll for timestep  t , produce as output  \mathbf{x}_{L+1} .




Accompaniment generation   Given input  \{\mathbf{x}_{1},...,\mathbf{x}_{L}\} , where  \mathbf{x}_{t}\in\mathbb{B}^{((n_{\text{tracks}}-1)\times 128)}  gives the melody and bridge tracks, generate  \{\mathbf{y}_{1},...,\mathbf{y}_{L}\} , where  \mathbf{y}_{i}\in\mathbb{B}^{128}  gives the piano track.




We vary the training length  L_{1}  and testing length  L_{2}  for varying levels of difficulty, parameterized as  (L_{1},L_{2}) . For next-timestep prediction, we use settings N1: (512,1024)  and N2: (1024,1024) . For accompaniment generation, we explore settings A1: (512,512) , A2: (512,1024) , and A3: (1024,1024) .






3.2 Model and Dataset



We use a 2-layer Transformer decoder with 4 heads, trained with a learning rate scheduler, early stopping and curriculum learning [19] on the sequence length.
We use the Chinese POP909 dataset [13, 20].
Every song contains four labels, at different temporal resolutions, at each timestep - tempo, section, chord and melody - but they are not aligned with the songs due to two variable-length errors: (i) silence at the start, and (ii) musical phrases that are not part of the labeling, such as pickup measures. Although (i) is trivial to eliminate, (ii) cannot be corrected with high precision in an automated way. So, we manually select the beat position at which the structural labels should start and provide this as a supplement to the dataset on our companion website. Further details on the dataset, training procedure and data alignment method are also provided there.






3.3 Baselines



We consider two types of baselines: (i) general PE, and (ii) PE designed with structure for music generation. For (i), we have Transformers without PE (NoPE), with APE [2] and with RPE [14, 21], as presented in Section 2.2. For (ii), we consider SymphonyNet [11] as the baseline for structurally-informed APE (S-APE/b) and use note order and measure order for structural labels. We also consider RIPO attention [12] as the baseline for structurally-informed RPE (S-RPE/b) and use relative pitch and onset information as relative structural distances.
We consider two possibilities for  \varphi  in NS-RPE:  \varphi=\texttt{chord}  (NS-RPE/c) and  \varphi=\texttt{section}  (NS-RPE/s). Our models differ from the baselines only in the PE method being used.








Methods	
Next-timestep Prediction	
Accompaniment Generation	


N1	
N2	
A1	
A2	
A3	


SSMD	
CS	
GS	
NDD	
SSMD	
CS	
GS	
NDD	
SSMD	
CS	
GS	
NDD	
SSMD	
CS	
GS	
NDD	
SSMD	
CS	
GS	
NDD	


 \downarrow 	
 \uparrow 	
 \uparrow 	
 \downarrow 	
 \downarrow 	
 \uparrow 	
 \uparrow 	
 \downarrow 	
 \downarrow 	
 \uparrow 	
 \uparrow 	
 \downarrow 	
 \downarrow 	
 \uparrow 	
 \uparrow 	
 \downarrow 	
 \downarrow 	
 \uparrow 	
 \uparrow 	
 \downarrow 	


Baselines	


NoPE	
7.20	
95.13	
94.19	
13.58	
7.21	
95.12	
93.52	
13.59	
53.09	
65.57	
33.55	
44.32	
54.85	
65.15	
69.61	
44.16	
54.99	
64.83	
69.33	
46.31	


APE	
10.62	
88.74	
91.35	
21.45	
6.92	
93.65	
90.98	
12.73	
49.48	
68.27	
22.77	
43.77	
54.42	
66.08	
48.23	
43.90	
49.87	
68.42	
45.13	
43.57	


RPE	
6.77	
93.62	
92.70	
12.75	
6.79	
93.66	
90.27	
12.51	
49.46	
66.88	
30.43	
48.64	
50.61	
66.98	
65.16	
55.56	
49.26	
68.26	
48.10	
61.42	


S-APE/b	
7.21	
95.13	
93.44	
13.58	
7.21	
95.11	
94.08	
13.59	
52.99	
65.48	
33.54	
44.14	
54.63	
64.99	
69.74	
44.10	
55.07	
64.79	
69.38	
46.96	


S-RPE/b	
7.21	
95.13	
93.84	
13.60	
7.20	
95.14	
93.83	
13.59	
53.04	
65.46	
33.71	
52.84	
54.70	
65.02	
69.58	
62.26	
54.74	
64.74	
69.27	
77.72	


Our Methods	


L S-APE	
7.42	
94.82	
94.41	
14.17	
7.46	
94.74	
93.24	
14.25	
30.65	
73.74	
34.41	
43.92	
30.47	
73.78	
70.52	
43.66	
30.22	
73.81	
71.42	
43.94	


S S-APE	
7.24	
95.03	
93.62	
13.71	
7.27	
95.05	
92.96	
13.74	
31.14	
75.20	
34.21	
43.62	
31.16	
75.19	
70.79	
43.52	
31.99	
74.77	
70.60	
43.56	


L S-RPE	
7.20	
95.05	
94.84	
13.58	
7.19	
95.07	
94.62	
13.59	
39.27	
69.73	
32.82	
44.60	
38.23	
70.82	
68.92	
45.25	
37.56	
70.73	
69.30	
45.74	


S S-RPE	
7.16	
95.13	
94.16	
13.53	
7.18	
95.07	
94.77	
13.57	
40.37	
68.88	
33.52	
44.61	
39.30	
70.13	
70.05	
45.68	
38.54	
69.65	
69.99	
47.16	


NS-RPE/c	
6.84	
93.76	
93.17	
12.84	
6.85	
93.83	
93.19	
12.77	
39.99	
69.99	
33.22	
46.37	
39.17	
71.24	
69.17	
47.43	
39.64	
70.88	
69.44	
47.63	


NS-RPE/s	
6.76	
93.77	
90.61	
12.62	
 \diagdown 	
 \diagdown 	
 \diagdown 	
 \diagdown 	
40.26	
69.19	
33.59	
50.59	
39.38	
70.36	
70.10	
47.25	
 \diagdown 	
 \diagdown 	
 \diagdown 	
 \diagdown 	





Table 1: Results for all tasks (see Section 3.1) and all metrics (see Section 3.5). SSMD: self-similarity matrix distance, CS: chroma similarity, GS: grooving similarity, NDD: note density distance.  \uparrow : higher values are better.  \downarrow : lower values are better.




3.4 Post-processing: Binarization and Velocity-encoding



To compare with the targets, we convert the probability output of the model into binary pianorolls. We adopt four methods of binarization for next-note prediction and use the mean square error to select the best method: (1) Threshold: use a fixed threshold as a step function to binarize. (2) Threshold with merge: after applying (1), fill the gaps between two occurrences of the same pitch when the gap length is below a certain value.
(3) Top- k  sampling: select the  k  highest probabilities and sample randomly from these.
(4) Top- k  sampling with merge: do (3), then use merge technique from (2).
For accompaniment generation, we employ a velocity-encoding method to allow continuous-valued pianorolls with expressive dynamics. For this, we linearly map the probability output to loudness.






3.5 Evaluation metrics



To assess the musical quality of the generated pianorolls, we use metrics from the literature to compare the struct
  - rev_ev_e6f0b3f7b620c88d42846650 · wrk_9312226b4682a3e5e839f473 · parsed_b322dc0c36889f0a0ca62780 [16000, 24000): ure, melody and rhythm of the target and the prediction.




Self-similarity matrix distance (SSMD)   With the chroma profile (number of occurrences of each pitch-class  C,C^{\#},...,\\
B ) over time for each pianoroll, we calculate the self-similarity matrix (SSM) as the cosine similarity between pairs of chroma profiles. SSMD is the mean absolute difference between the SSMs of the target and the prediction [22].




Chroma similarity (CS)   The chroma onset vector of a half-measure in a pianoroll gives the number of onsets for each pitch-class in that half-measure. CS is given by the cosine similarity of chroma onset vector pairs, where one vector comes from the target pianoroll and the other comes from the corresponding half-measure of the predicted pianoroll [22].




Grooving similarity (GS)   For a pianoroll, we obtain a histogram of the number of onsets, calculated at a resolution of  1/16^{th}  notes. GS is the overlap between the note onset histograms of the target and the prediction.




Note density distance (NDD)   Note density is the number of pitches in every  1/16^{th}  note. NDD is the mean absolute difference between corresponding  1/16^{th}  notes of the target and the prediction [23].








4 Results and Discussion



We present the highlights of our findings, which are given in Table 1. The differences between the PE methods in next-timestep prediction are small. This corresponds well with our comparison of the target and generated pianorolls, which look nearly identical and sound highly similar. In contrast, the results on accompaniment generation are more varied and merit a detailed look.




We begin with SSMD since our focus is the infusion of structural information. We observe that each of our PEs outperform all baselines on SSMD in accompaniment generation, with S-APE achieving the best SSMD by a large margin. For a qualitative perspective on this finding, we plot the SSMs for one sample which falls within the 50 best SSMDs for four different PE methods on setting A2 in Fig. 2. The baseline SSMs lack even the coarse structure, while our PEs ably reproduce the large-scale similarity features. On zooming into the bottom-right section of the SSMs, outlined in red in Fig. 2, we see that S-APE misses the finer structural details. On the other hand, NS-RPE/c can capture small-scale, high-frequency information. We hypothesize that it is capable of doing so because the nonstationary kernel  \kappa_{\varphi}  from Eq. 4 models variation within uniform musical blocks. We can potentially use this to enhance the diversity of generation and produce heterogeneous structures at multiple scales.




Coming to CS, our PEs also comfortably outperform the baselines. While this result underlines the ability of our framework to model melodic features, it also indicates that our structural labels are favourable for incentivizing musically-relevant features, such as tonal consistency. The latter point is made stronger when we compare our StructurePE variants against the baseline structure-informed PEs across tasks and metrics. The better performance of our PEs demonstrates that the type and quality of structural information is crucial.




On GS and NDD, our methods outperform the baselines but the margins are not large. This matches our observation that the generated music, both in the baselines and our methods, are indeed missing notes. However, on listening to the music generated by our models, we argue that it works better as an accompaniment, compared to the baselines. In future work, we will confirm this with a listening study.




Zooming out, we see that NoPE is at par with the other methods on most metrics for both tasks. This surprising finding agrees with previous work from NLP showing that NoPE implicitly and flexibly captures positional information [24, 25]. However, recent work on PE modules for music generation fail to include NoPE as a baseline [11, 12, 7]. We argue that NoPE should be considered a serious contender and included in future work on music generation with Transformers.




Finally, in terms of length generalization, APE performs poorly on N1, which is in line with the literature [16]. However, it performs at par (CS, SSMD) or better (NDD) than other baselines on A2. This challenges the prevailing notion that, compared to RPE, APE is bad at length generalization as it solely represents absolute positions [26].






5 Conclusion



In this paper, we examined how structural information about musical signals can be leveraged via PE to improve music generation with Transformers. Using a novel framework with three PE variants, we found that, compared to several baselines, our methods particularly improve the structural and melodic properties of the generated music, while also boosting rhythm and polyphony. A qualitative analysis showed that our methods reproduce the overall musical structure of the target and have the ability to represent fine structural details.






References



      
[1]

Louis Bigo,


Modeling Musical Scores Languages,


HDR dissertation, Université de Lille, 2023.



      
[2]

Ashish Vaswani, Noam Shazeer, Niki Parmar, and Jakob Uszkoreit, et al.,


“Attention Is All You Need,”


NeurIPS, 2017.



      
[3]

Yu-Siang Huang and Yi-Hsuan Yang,


“Pop Music Transformer: Beat-based Modeling and Generation of Expressive Pop Piano Compositions,”


ACM International Conference on Multimedia (MM), 2020.



      
[4]

Yi Ren, Jinzheng He, Xu Tan, and Tao Qin, et al.,


“PopMAG: Pop Music Accompaniment Generation,”


MM, 2020.



      
[5]

Shulei Ji, Xinyu Yang, and Jing Luo,


“A Survey on Deep Learning for Symbolic Music Generation: Representations, Algorithms, Evaluations, and Challenges,”


ACM Comput. Surv., vol. 56, no. 1, 2023.



      
[6]

Shih-Lun Wu and Yi-Hsuan Yang,


“The Jazz Transformer on the Front Line: Exploring the Shortcomings of AI-composed Music through Quantitative Measures,”


ISMIR, 2020.



      
[7]

Wen-Yi Hsiao, Jen-Yu Liu, Yin-Cheng Yeh, and Yi-Hsuan Yang,


“Compound Word Transformer: Learning to Compose Full-Song Music over Dynamic Directed Hypergraphs,”


AAAI, 2021.



      
[8]

Wenhu Chen, Yu Su, Yilin Shen, and Zhiyu Chen, et al.,


“How Large a Vocabulary Does Text Classification Need? A Variational Approach to Vocabulary Selection,”


NAACL, 2019.



      
[9]

Bo Zheng, Li Dong, Shaohan Huang, and Saksham Singhal, et al.,


“Allocating Large Vocabulary Capacity for Cross-Lingual Language Model Pre-Training,”


NAACL, 2021.



      
[10]

Noam Wies, Yoav Levine, Daniel Jannai, and Amnon Shashua,


“Which transformer architecture fits my data? A vocabulary bottleneck in self-attention,”


ICML, 2021.



      
[11]

Jiafeng Liu, Yuanliang Dong, Zehua Cheng, and Xinran Zhang et al.,


“Symphony Generation with Permutation Invariant Language Model,”


ISMIR, 2022.



      
[12]

Zixun Guo, J. Kang, and D. Herremans,


“A Domain-Knowledge-Inspired Music Embedding Space and a Novel Attention Mechanism for Symbolic Music Modeling,”


AAAI, 2023.



      
[13]

Ziyu Wang, Ke Chen, Junyan Jiang, and Yiyi Zhang, et al.,


“POP909: A Pop-song Dataset for Music Arrangement Generation,”


ISMIR, 2020.



      
[14]

Peter Shaw, Jakob Uszkoreit, and Ashish Vaswani,


“Self-Attention with Relative Position Representations,”


ACL, 2018.



      
[15]

Yi Tay, Mostafa Dehghani, Dara Bahri, and Donald Metzler,


“Efficient Transformers: A Survey,”


ACM Comput. Surv., 2022.



      
[16]

Antoine Liutkus, Ondřej Cífka, Shih-Lun Wu, and Umut Simsekli, et al.,


“Relative Positional Encoding for Transformers with Linear Complexity,”


ICML, 2021.



      
[17]

Krzysztof Marcin Choromanski, Shanda Li, Valerii Likhosherstov, and Kumar Avinava Dubey, et al.,


“Learning a Fourier Transform for Linear Relative Positional Encodings in Transformers,”


2023,


preprint arXiv:2302.01925.



      
[18]

Marc G Genton,


“Classes of Kernels for Machine Learning: A Statistic
  - rev_ev_28e7e5410703724ba8bb0063 · wrk_9312226b4682a3e5e839f473 · parsed_b322dc0c36889f0a0ca62780 [24000, 25536): s Perspective,”


JMLR, vol. 2, 2001.



      
[19]

Yoshua Bengio, Jérôme Louradour, Ronan Collobert, and Jason Weston,


“Curriculum learning,”


ICML, 2009.



      
[20]

Shuqi Dai, Huan Zhang, and Roger B Dannenberg,


“Automatic Analysis and Inﬂuence of Hierarchical Structure on Melody, Rhythm and Harmony in Popular Music,”


Joint Conference on AI Music Creativity (AIMC), 2020.



      
[21]

Cheng-Zhi Anna Huang, Ashish Vaswani, Jakob Uszkoreit, and Noam Shazeer, et al.,


“Music Transformer: Generating Music with Long-Term Structure,”


ICLR, 2019.



      
[22]

Shih-Lun Wu and Yi-Hsuan Yang,


“MuseMorphose: Full-Song and Fine-Grained Music Style Transfer with Just One Transformer VAE,”


TASLP, 2022.



      
[23]

Behzad Haki, Marina Nieto, Teresa Pelinski, and Sergi Jordà Puig,


“Real-time drum accompaniment using transformer architecture,”


AIMC, 2022.



      
[24]

Yao-Hung Hubert Tsai, Shaojie Bai, Makoto Yamada, and Louis-Philippe Morency, et al.,


“Transformer Dissection: An Unified Understanding for Transformer’s Attention via the Lens of Kernel,”


EMNLP-IJCNLP, 2019.



      
[25]

Adi Haviv, Ori Ram, Ofir Press, and Peter Izsak, et al.,


“Transformer Language Models without Positional Encodings Still Learn Positional Information,”


EMNLP, 2022.



      
[26]

Amirhossein Kazemnejad, Inkit Padhi, Karthikeyan Natesan Ramamurthy, and Payel Das et al.,


“The Impact of Positional Encoding on Length Generalization in Transformers,”


2023,


preprint arXiv:2305.19466.



    




  - rev_ev_4b49e82dc980ea90e148f85a · wrk_9976a3fa9af0985a71cfbdec · parsed_b81efd22e66ae7e23a811529 [0, 8000): 
Symphony Generation with Permutation Invariant Language Model


Abstract

    
In this work, we propose a permutation invariant language model, SymphonyNet, as a solution for symbolic symphony music generation. We propose a novel Multi-track Multi-instrument Repeatable (MMR) representation for symphonic music and model the music sequence using a Transformer-based auto-regressive language model with specific 3-D positional embedding. To overcome length overflow when modeling extra-long symphony tokens, we also propose a modified Byte Pair Encoding algorithm (Music BPE) for music tokens and introduce a novel linear transformer decoder architecture as a backbone. Meanwhile, we train the decoder to learn automatic orchestration as a joint task by masking instrument information from the input. We also introduce a large-scale symbolic symphony dataset for the advance of symphony generation research. Empirical results show that the proposed approach can generate coherent, novel, complex and harmonious symphony as a pioneer solution for multi-track multi-instrument symbolic music generation.

  










1 Introduction



Symphony is one of the most complex and brilliant musical composition forms in human history, where many instruments are intertwined to express rich human emotions. The past decade has seen the rapid development and tremendous success of the symbolic music generation in both research and industrial field [1, 2, 3]. Most current works follow conventional text modeling and generation method by applying language model to sequences of symbolic musical events  [4, 5, 6]. However, symphony modeling and generation still constitutes in itself a considerable challenge since symphony
music sequences differ from text sequences in various aspects.




Natural language could be modeled as a purely linear sequence constructed strictly by a sequential order of words. Symphony scores, on the other hand, are usually viewed as two-dimensional symbolic sequences in which many notes can be played concurrently. Notes in a symphony score are semi-permutation invariant. More specifically, as shown in Fig. 1, the blue box indicates the musical instrument tracks, and the corresponding staves on the right side are permutation invariant. Similarly, the notes inside the red box are also permutation invariant. In contrast, notes in the upper yellow box are permutation variant since each note is played sequentially. Changes in the order of notes will impair the music itself. The yellow box at the bottom is a more complicated situation: a permutation variant note sequence in general containing permutation invariant notes. Simply flattening the score into a 1-D text-like sequence may damage the local structure of music [7]. To address this problem, we propose the Multi-track Multi-instrument Repeatable (MMR) representation with particular 3-D positional embedding in Section 3 which fully considers the properties of semi-permutation invariance in symbolic music scores.




Moreover, when comparing music scores with text, conventionally notes could be considered as characters, while intervals or chords are comparable to words. Modeling musical events at note level is a common practice [8, 5, 6, 9]. However, this may be confronted with similar problems in char-level text generation, such as extremely long sequences and less meaningful individual tokens. Word-level tokenization suffers from large vocabulary size and out of vocabulary (OOV) problems. Byte Pair Encoding (BPE) [10, 11] subword tokenization is a tradeoff between word-level and character-level tokenization. Inspired by BPE, we propose the Music BPE algorithm in Section 4, which could automatically aggregate notes to intervals and chords as subwords without a pre-defined vocabulary and construct music sequences with richer semantics.




 Refer to caption 

Figure 1: A simple example of Multi Instruments & Multi Tracks & Repeat Instruments symphony score.


Generating symphony music with proper instruments for different tracks is another challenging task. Recent work like Arranger [12] focuses on instrumentation by learning to separate parts from the mixture in symbolic multi-track music. However, it does not incorporate music generation task. In this paper, we present a unique linear transformer decoder architecture for instrument classification with joint-task training, which allows the model to learn auto-orchestration rather than relying on instrument information as an pre-defined input source.  [13, 5, 14, 15].




The contributions of this paper are presented as below:


• 

We propose a novel Multi-track Multi-instrument Repeatable (MMR) representation for symphony music, including particular 3-D positional embedding designed to address the semi-permutation invariant challenge in symphony generation. Our method is also compatible with all existing symbolic music ensembles, including but not limited to piano solo, quartet and pop band music.




• 

We propose a novel algorithm, Music BPE, to model the symbolic music at subword-level. Furthermore, we found that our Music BPE algorithm could aggregate notes to intervals and chords, which are consistent with common chords summarized by human musicians.




• 

We introduce SymphonyNet, a novel music generation model with joint-task training for instrument classification based on our proposed MMR representation and Music BPE. The model can learn the proper orchestration according to the distribution of the notes.




• 

We collect a symphony MIDI dataset, consisting of  46,359  high-quality MIDI files with multiple instruments and tracks to advance researches on symphony generation with deep learning.










2 Related Work






Name	
Time Unit	
Representation	
Backbone Model	
Type of Music	
Instruments	


DeepBach [1]	
Fixed-length grid	
N/A	
Bi-directional RNN	
Chorales	
Fixed Ensemble	


MuseGAN [16]	
Fixed-length grid	
N/A	
GAN	
Multi-track	
Fixed Ensemble	


Music Transfor. [4]	
MIDI-event timeshift	
N/A	
Vanilla Transformer	
Piano	
N/A	


Pop MT [8]	
Beat and note duration	
REMI	
Transformer-XL	
Piano	
N/A	


CWT [6]	
Beat and note duration	
Compound Word	
Linear Transformer	
Piano	
N/A	


Musenet [13]	
MIDI-event timeshift	
Token Aggregation	
GPT-2	
Multi-track	
Not Repeatable	


PopMAG [5]	
Beat and note duration	
MuMIDI	
Transformer-XL	
Multi-track	
Not Repeatable	


LakhNES [14]	
MIDI-event timeshift	
Token Aggregation	
Transformer-XL	
Multi-track	
Fixed Ensemble	


MMM [15]	
MIDI-event timeshift	
Hierarchical	
GPT-2	
Multi-track	
Repeatable	


This work	
Beat and note duration	
MMR	
Linear Transformer	
Multi-track	
Repeatable	


PiRhDy [17]	
Fixed-length grid	
Fusion module	
RNN with attention	
Multi-track	
Not Repeatable	


MusicBert [9]	
Beat and note duration	
OctupleMIDI	
Roberta	
Multi-track	
Not Repeatable	



Table 1: An overview of time unit, representation, backbone model and music type in existing works, above for generation works and below for understanding works. 


We organize some existing works in Table 1 in terms of five aspects of symbolic music modeling: time unit, representation method, backbone model, music type and the ability to model music with repeat instruments. Generation works are presented above and understanding works are presented below. Pianoroll, MIDI event timeshift, and Beat-based onset and duration are the mainstream time units in music generation and understanding tasks. However, Pianoroll divides music into fixed-length grids, and MIDI format provides overprecise timeshift events, both suffering from sparsity problems, which raises another handicap for applying deep learning models in this multi-track generation.
Pop Music Transformer [8] is the first attempt to introduced the beat-based REMI representation in music generation. It supports variable-length duration of notes, which is more musically inspired. Compound Word [6], derived from REMI representation, classifies the sequence of REMI into note-relate
  - rev_ev_e109177f65853697810dfd01 · wrk_9976a3fa9af0985a71cfbdec · parsed_b81efd22e66ae7e23a811529 [8000, 16000): d or metric-related events, which are then aggregated, greatly decreasing the sequence length.. This has engendered a new trend of beat-based symbolic music generation.




Language models are now prevalent in natural language processing tasks [18]. However, applying language models to the creation of multi-track music remains challenging.
MuMIDI [5] and OctupleMIDI [9] models multiple attributes of one note in one sequence step and also incorporates instrument tokens for multi-track representation. However, if one musical piece contains more than one track for the same instrument, their representation could not distinguish them in different tracks. MMM [15] introduced a MIDI-event-like representation, creating a time-ordered sequence of musical events for each track and concatenating several tracks into a single sequence. However, MMM adopts time-delta tokens and fixed positional encoding which weakens the note-level correlation and structure between tracks. MuseBert [7] proposes a permutation invariant bert-like language model with generalized relative position encoding (RPE) which, however, is not compatible with multi-track music generation.




Though various symbolic music representation strategies have been proposed, few are compatible with multi-track music with repeatable instruments or tracks, such as the symphony. Furthermore, permutation invariance of music, as is discussed in Section 1, has scarcely been considered. To our knowledge, this work proposes the first representation and tokenization method to encode music with multiple repeatable instruments and multiple repeatable tracks and designs a universal and effective strategy for generating symphony music with permutation invariant language model.






3 Multi-track Multi-instrument Repeatable Representation



To further analyze the symphony generation task, it is crucial to understand the difference between the symphony format and other genres of music.


• 

Single Instrument in Single Track. No more than one note is played at any timestep by one instrument. Also called monophonic music. e.g., flute.




• 

Multi Instruments & Each in Single Track. Only one note for each instrument is played at any timestep. e.g., quartet singing.




• 

Single Instrument in Multi Tracks. There are multiple notes played in each timestep while only one instrument. e.g., piano.




• 

Multi Instruments & Multi Tracks & No Repeat Instrument. There are multiple notes played in each timestep. No constraint on the number of instruments and all instruments are unique. e.g., classical pop band with only drum, electric guitar and bass.




• 

Multi Instruments & Multi Tracks & Repeat Instruments. Instruments are not unique and multiple same instruments can play different notes on different tracks, e.g., symphony.








For the last case, it’s a common practice to merge the same instruments into a single track in previous works. However, it may damage the intrinsic structure of symphony music. For example, this may cause a violin to play polyphonic notes, or even intermingle multiple melody lines. Our proposed Multi-track Multi-instrument Repeatable (MMR) representation models repeated instruments separately, which could capture more heuristic musical information within a single track. Since our MMR representation is aimed at symphony modeling, it is also compatible with all existing music ensembles.




 Refer to caption 

Figure 2: An example of MMR representation and illustration of Music BPE process


3.1 Structural and Controlling Token



We consider that special tokens perform two primary functions in a symphony music generation task: 1) To represent the musical structures of notes. 2) To control the model output during the inference phase.




Score We use a pair of  [BOS]  and  [EOS]  tokens to designate the beginning and end of a symphony score.




Measure Different from [5, 8], we ascribe a pair of  [BOM_{i}]  and  [EOM]  to indicate the beginning and end of a measure, the character  i  to represent the total length of the current measure. The length of a measure is calculated by time signature, and we choose 32th note as the smallest unit of time. For example, a 4/4 time signature indicates four quarter notes length per measure, which is equal to the length of thirty-two 32th notes. In that case, character  i  equals 32, and the measure beginning token is  [BOM_{32}] 




Chord The chord token is a valuable indicator of how generally notes are arranged in the current measure. We pre-define  132  common types of chord token and pre-compute chord tokens with a rule-based algorithm proposed in [6], such as C major seventh chord marked as token  [C_{maj7}] .




Track Unlike any previous works, we do not explicitly encode the track and instrument transformation in a single token. A change track token  [CC]  only signifies the start of a new track for the latter controlling purpose. Section 5 will further explore the traits of tracks and instruments and the approaches of differentiating tracks.




Position A position token stands for the onset of a note within the measure, represented by the token  [POS_{j}] . The following event tokens are controlled by the current position token until another position token shows up. The character  j  means the number of the current unit of time position. For example, a  [POS_{48}]  indicates the 48th unit time position.




To summarize, structural and controlling tokens are designed to specify the general time-spatial features of notes, such as the time a note is to be played and the track it locates. In this work, these tokens are mandated with a sequential order, as a measure token shall be followed by a chord token, which altogether represents in a explicit way the measure order as shown in Fig. 3.






3.2 Note-Related Tokens



A note in music scores could be defined in five attributes: pitch, duration, onset, track and instrument. Pitch and duration are content-related and the others are position-related. The latter will be discussed in Section 5. To avoid the long-tail problem, we regard pitch and duration to be distinct note properties and construct two separate vocabularies for model input. Then we aggregate note pitches with identical duration and onset by our proposed Music BPE algorithm, as will be described in the next section.








4 Music Byte Pair Encoding



As shown in Fig. 2, a complex chord is constructed by several notes at the same position in a measure, which can be deconstructed into two common and simple intervals. Unlike natural language, notes played at the same position are permutation invariant. Changing the order of notes in a chord does not affect its sound or meaning. For instance, a Chord  C  consists of ( C4 ,  E4 ,  G4 ), which is equal to ( G4 ,  C4 ,  E4 ). This intrinsic property may conflict with the typical natural language processing job, imposing a new constraint on the use of conventional tokenization methods such as standard BPE.




In this work, we propose a novel encoding approach, Music Byte Pair Encoding (Music BPE), for multi-track symbolic music sequence tokenization and preprocessing to exploit the semantics of music events and minimise the length of the input context from a representation standpoint. Different from the original BPE algorithm, our proposed Music BPE is based on concurrence of notes rather than adjacency of characters.




Our implementation of Music BPE is shown in Algorithm 1. As is mentioned in Section 1, a note has five attributes: pitch, duration, position, track and instrument, while the instrument depends utterly on track within the same measure. Formally, in a piece of symbolic music, we define a maximum set of two or more notes




	
 \{(pi,du,po,tr)\mid\text{where }du,po,tr\text{ is constant}\} 	
	


as a mulpi (multiple pitches), i.e., a maximum set of notes that have the same duration at the same global position and within the same track, equivalent to a "word" in the BP
  - rev_ev_6c187cd0b94e62eba590ec66 · wrk_9976a3fa9af0985a71cfbdec · parsed_b81efd22e66ae7e23a811529 [16000, 24000): E algorithm.





Algorithm 1  Music BPE

Input: A multi-set of mulpies  B  

Parameter: desired dictionary size  n 

Output: Merged dictionary  V 





            1:
            
            
           Let  V=\{\{p\}\mid p\in[0,128)\} .




            2:
            
            
           Let  C  be an empty multi-set




            3:
            
            
           for all  mulpi\in B  do






            4:
            
            
             mulpi\leftarrow\{\{p\}\mid p\in mulpi\} 




            5:
            
            
            for all  \{P_{1},P_{2}\}\subseteq mulpi  do






            6:
            
            
             Insert  (P_{1},P_{2})  into  C .




            7:
            
            
            end for



            8:
            
            
           end for



            9:
            
            
           while  |V|<n  do

 



            10:
            
            
            Let  (P_{1},P_{2})  be the most frequent pair in  C .




            11:
            
            
             V\leftarrow V\cup\{P_{1}\cup P_{2}\}  



            12:
            
            
            for all  mulpi\in B  do






            13:
            
            
             if  \{P_{1},P_{2}\}\subseteq mulpi  then






            14:
            
            
              for all  Q\in mulpi-\{P_{1},P_{2}\}  do






            15:
            
            
               Delete  (Q,P_{1}),(Q,P_{2})  from  C .




            16:
            
            
               Insert  (Q,P_{1}\cup P_{2})  into  C .




            17:
            
            
              end for



            18:
            
            
               mulpi\leftarrow(mulpi-\{P_{1},P_{2}\})\cup\{P_{1}\cup P_{2}\} 




            19:
            
            
             end if



            20:
            
            
            end for



            21:
            
            
           end while



            22:
            
            
           return  V 









We collect notes with the same global position and the same duration in the same track from each music piece to construct a bag of mulpies. The vocabulary list is initialized with  128  MIDI pitches, where each token represents a pitch-set containing a single pitch. Every time we locate all concurrent pairs of tokens in the bag of mulpies, merge the most frequent pair (’ P_{1} ’, ’ P_{2} ’) into a new symbol  P  and replace the pair with the new symbol in each mulpi until the vocabulary size reaches the maximum limit. A further discussion on the results of the Music BPE algorithm and its effectiveness on our symphony dataset will be presented in Section 5.






5 SymphonyNet Details



5.1 The 3-D Positional Embedding



 Refer to caption 

Figure 3: A illustration of the spatial and structural attributes of MMR sequence (left) and the way it is compressed and organized as model input (right).


Transformer [19] is the most used backbone for language model, which is designed permutation invariant: if the positional encoding is not added, disrupting the order of the inputs will yield the same output, for transformer model treats inputs as a set during self-attention. Therefore, considering this property of Transformer, we design a particular 3-D positional embedding to represent such a semi-permutation invariant feature as shown in Fig. 3. Event tokens follow a semi-permutation variant order on both the measure order and the note order axes. For example, notes played on the same position share the same note positional embedding. In contrast, the track axis is entirely permutation invariant since we only need track embeddings to differentiate tracks other than a sequential order. We use the red curves to illustrate the musical moving trajectory of event tokens to better understand how we compress the spatial and structural sequence of the event tokens into one dimension and send them to the model. At last, we add all constructed embeddings vertically as the model input. To address the extraordinarily long symbolic music sequences challenge, we employ the linear transformer [20] as the backbone of our model to satisfy the length constraint. The model follows a decoder-only fashion, and we design different feed-forward heads for four attributes of musical events, which are Instrument, Track, Duration, and Event tokens as shown in Fig. 3.






5.2 Joint Task with Instrument Classification



We mask instrument information for every input token at the input side, and anticipate that the model will learn instrumentation from the output side with instrument loss. This will turn a succession of simple, blank notes into a fully orchestrated piece of music, analogous to colouring a black-and-white painting. This design is motivated by two primary concerns. First, we investigate the possibility if other instrument may play a certain instrument’s note track. Therefore, that is a case for the model to determine to what degree the instrument fits the track’s notes and how instruments interact with one another across tracks. For instance, it is allowed to substitute the piano for the marimba in some musical compositions. The intrinsic nature of a pre-assigned instrument for notes reduces the diversity of training data.








6 Experiments and Results



This section introduces the novel symphony dataset we propose and presents two stages in the training process11
            1
            
            
            
          Our code, demos, dataset and further analysis can be accessed at https://symphonynet.github.io. Secondly, we describe controllable methods to generate music under certain condition before we provide findings from Music BPE and compare them with the specific musical knowledge. Lastly, a human evaluation result analysis and scoring on several excerpts generated by different models will be presented.




6.1 Symphony Dataset



To tackle the obstacles of the symphony generation research, we gather a big corpus of symphonic music from multiple online sites and conduct a extensive data cleaning. The average duration of the 46,359 MIDI files containing multiple instruments and tracks, mostly symphony, is 4.26 minutes. The collection contains more than 279 million notes and 567 million tokens in MMR forms. Our symphony dataset is, to the best of our knowledge, the first worldwide large-scale symbolic symphonic music dataset, which might serve as a foundation for future work in multi-track music production.






Figure 4: The training and validation curves of different models and the Music BPE note aggregation results.




6.2 Training Details



In our experiment, the model adopts  4096  as the length of input sequence. We set the embedding size for event tokens, durations, instruments and 3-D positional embedding to  512 . The final size of event token vocabulary is assigned to  1000  after running Music BPE algorithm and the vocabulary size of durations, instruments, 3-D positional embeddings are derived from the dataset. The linear transformer decoder contains  12  self-attention layers and each layer consists of 16 attention heads. SymphonyNet is trained with eight 2080 Ti GPU and we use a batch size of  128  and an AdamW [21] optimizer with a learning rate of  3\times 10^{-4} .






6.3 Music BPE Result



After constructing a vocabulary list of length  1,000  with Music BPE algorithm, the top-5 merged pairs shown in Fig. 4 with the highest frequency are: ( D4 ,  F4 ), ( C4 ,  E4 ), ( E4 ,  G4 ), ( D4 ,  D5 ), and ( G4 ,  G5 ), which are usual intervals occurring in symphony divisi passages. After applying Music BPE on the whole music corpus, the average token length of a  mulpi  shortens to half (from  2.28  to  1.13 ), also reducing the burden of modeling ultra-long symphony sequences.






6.4 Ablation Study and Human Evaluations



We train a linear transformer decoder model with the vanilla positional encoding
  - rev_ev_b50fbcaa2a87bfef01a32460 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [0, 8000): 
Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation



Manvi Agarwal

  
Changhong Wang

  
Gaël Richard
††thanks: 
Preprint. Manuscript submitted for review.
All authors are based at Information Processing and Communications Laboratory (LTCI), Télécom Paris, Institut Polytechnique de Paris, France.
This work was funded by the European Union (ERC, HI-Audio, 101052978). Views and opinions expressed are however those of the author(s) only and do not necessarily reflect those of the European Union or the European Research Council. Neither the European Union nor the granting authority can be held responsible for them.


Abstract

    
While music remains a challenging domain for generative models like Transformers, a two-pronged approach has recently proved successful: inserting musically-relevant structural information into the positional encoding (PE) module and using kernel approximation techniques based on Random Fourier Features (RFF) to lower the computational cost from quadratic to linear. Yet, it is not clear how such RFF-based efficient PEs compare with those based on rotation matrices, such as Rotary Positional Encoding (RoPE). In this paper, we present a unified framework based on kernel methods to analyze both families of efficient PEs. We use this framework to develop a novel PE method called RoPEPool, capable of extracting causal relationships from temporal sequences. Using RFF-based PEs and rotation-based PEs, we demonstrate how seemingly disparate PEs can be jointly studied by considering the content-context interactions they induce. For empirical validation, we use a symbolic music generation task, namely, melody harmonization. We show that RoPEPool, combined with highly-informative structural priors, outperforms all methods.

  



Index Terms: 
music generation, symbolic music, transformers, positional encoding, kernels, attention, rotary positional encoding.




I Introduction



Generative models have been attracting increasing interest due to their impressive capability to produce high-quality, realistic samples. Among the ingredients necessary for obtaining this superior performance, two play a key role: voluminous data and ever-increasing parameter counts [1].
Domains with large-scale datasets, such as vision, text and speech, use these ingredients to obtain effective large models. In contrast, since music lacks large publicly-available datasets, it is necessary to find new ways to efficiently use existing small-scale datasets.




Another important ingredient is recent architectural advances, such as the development of Transformers and attention.
Music has been no stranger to this phenomenon. However, music generated by such models often lacks essential properties that characterize human-generated ‘real’ music, such as long-term coherence and multi-resolution organization [2].
One simple way of improving music generation is to embed prior knowledge about musical structure into data-driven Transformers [3, 4, 5] through the positional encoding (PE) module [6, 7, 8, 9], which has proven to be a good way to replace the usual (structure-free) PE without an increase in complexity.




Despite their success, Transformers have a bottleneck: their complexity scales quadratically with sequence length. This can be reduced to a linear cost by using kernel approximations [10, 11].
Recently, low-complexity Transformers were combined with musically-relevant structural information with F-StrIPE [12], which generalizes an older, structure-free PE method, Stochastic Positional Encoding [13], by using Random Fourier Features (RFF) [14].
However, an efficient PE that is conspicuously missing as a benchmark here is Rotary Positional Encoding (RoPE) [15]. Conversely, works that investigate RoPE overlook RFF-based efficient PEs, though Stochastic Positional Encoding (SPE) was the first linear-complexity relative positional encoding.



 Refer to caption 
Fig. 1: Top: Efficient attention enriched with positional information can be viewed as a Tensor Product Kernel operating on context similarity and content similarity. Bottom: Relationship of the three positional encoding methods discussed in this paper (RoPE, F-StrIPE and RoPEPool)


This reveals a gap in the understanding of efficient positional encoding: how can we comparatively analyze efficient PEs that are based on Random Fourier Features, such as SPE and F-StrIPE, with efficient PEs that are based on rotation matrices, such as RoPE and its variants? A cursory reading of the literature reveals that most works compare PEs largely on a task-dependent basis, with some notable exceptions that also provide insights into the characteristics of different PE methods [16, 17, 18]. We follow the latter line of thought, comparing PEs not just empirically through task performance, but also from a theoretical perspective, using kernel methods.




We present three contributions in this paper, which are summarized in Fig. 1.




First, we unify RFF-based PEs and rotation-based PEs into a common framework based on a canonical form of PE-enriched linear attention. We characterize this canonical form as a tensor product kernel operating on two spaces: one encoding similarity in terms of content and the other encoding similarity in terms of context. By studying the context similarity kernels produced by RoPE and F-StrIPE, we make it possible to compare the forms of attention they induce.




Second, we introduce a novel offshoot of RoPE, called RoPEPool, which, unlike RoPE and F-StrIPE, is capable of extracting causal relationships from temporal data. We do this by framing PE-enriched attention as feature transforms applied to queries and keys and outline the feature transforms corresponding to RoPE and F-StrIPE. We find that F-StrIPE relies on the cross-dimension independence property to use pooling on its feature transform, while RoPE approximates attention by using its feature transform without pooling. We use this insight to combine RoPE’s feature transform with the pooling operation to induce cross-dimension interactions, yielding RoPEPool. We use a synthetic dataset to illustrate the rich relationship between content similarity and context similarity in RoPEPool.




Third, we provide new insights to explain why rich contextual information in positional encoding leads to better performance. We probe this idea empirically with an application to symbolic music generation. In particular, we use the melody harmonization task to comparatively assess the performance of RoPE, F-StrIPE and RoPEPool on different types of contextual information. We find that RoPEPool with highly-informative structural priors performs the best on our chosen task. We make our notion of the content-context interaction precise by computing the mutual information between the content and the context under different types of contextual information. We show that performance correlates strongly with mutual information and we provide a phenomenological analysis of how the performance of different PE methods changes as context carries more information about content.




The rest of this paper is organized as follows. In Section II, we explain the background literature needed to set the stage for our work. Section IIIshows how different PEs can be studied using a unified framework of PE-enriched attention as well as present and analyze our novel PE method, RoPEPool. In Section IV, we introduce the experimental protocols we use for empirically validating the ideas we present in Section III. In Sections V and VI, we present the results of our empirical enquiry and show that the concepts developed in Section III are valid for real datasets.






II Background



In the rest of the paper, we use  x  for scalars,  \mathbf{x}  for vectors and  \mathbf{X}  for matrices. Further, we use the convention “ \mathbf{Q}/\mathbf{K} ” to mean “ \mathbf{Q}  respectively  \mathbf{K} ”.




II-A Transformers, Atte
  - rev_ev_32454d8d6547aa4fe3267eda · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [8000, 16000): ntion and Positional Encoding



The Transformer [19] is a sequence-to-sequence architecture. Unlike recurrent neural networks, which perform sequential processing, Transformers process all timesteps in a sequence parallely using a mechanism called attention. Given a sequence  [\mathbf{x}_{1},...,\mathbf{x}_{T}]  as input, each element of the output sequence is computed as:




	
 \displaystyle\mathbf{y}_{m}=\frac{\sum_{n}\mathsf{a}_{mn}\mathbf{v}_{n}}{\sum_{n}\mathsf{a}_{mn}}\text{ with }\mathsf{a}_{mn} 	
 \displaystyle=\text{exp}\bigg(\frac{a_{mn}}{\sqrt{D}}\bigg) 	
	
(1)	


	
 \displaystyle a_{mn} 	
 \displaystyle=\mathbf{q}_{m}\mathbf{k}_{n}^{\top} 	
	
(2)	


where  a_{mn}  is the attention coefficient or “similarity score” for a pair of timesteps  (m,n) .
Inputs  \mathbf{x}_{m}  are transformed with linear layers to obtain queries  \mathbf{q}_{m} , keys  \mathbf{k}_{m}  and values  \mathbf{v}_{m} .
Because attention does parallel processing, it lacks the notion of causality.
This makes Transformers invariant to permutations in the temporal order of inputs. Hence, positional encoding (PE) is used to provide the model with a sense of time. Positional information can be included in two places: at the input (i.e., via  \mathbf{x}_{m} ) or during attention computation (i.e., via  a_{mn} ). Here, we focus on the latter approach, which is called Relative Positional Encoding (RPE).






II-B Efficient Attention with Positional Information



The computational cost of attention scales quadratically with sequence length. To bring this cost down to the linear regime, kernelized attention was proposed:




	
 \mathsf{a}_{mn}=\mathcal{K}(\mathbf{q}_{m},\mathbf{k}_{n})=\mathbb{E}\Big[\phi(\mathbf{q}_{m})\phi(\mathbf{k}_{n})^{\top}\Big] 	
	
(3)	


where  \mathcal{K}  is a positive definite kernel and  \phi(\mathbf{x}):\mathbb{R}^{D}\to\mathbb{R}^{D_{\phi}}  defines a randomized feature map for  \mathbf{x}  [11, 20, 21, 22]. Since it uses multiple instantiations,  \phi  captures, on average, the relationship between  \mathbf{q}_{m}  and  \mathbf{k}_{n} , typified by  \mathcal{K} . As a result, coefficients  \mathsf{a}_{mn}  do not need to be computed explicitly, which produces linear-complexity Transformers.




This efficient, kernelized formulation cannot be directly used with RPE which, as introduced in [23], requires the explicit computation of attention coefficients  a_{mn} .
This lacuna was filled by Stochastic Positional Encoding [13], which, uses the following canonical form of PE-enriched exact attention:




	
 a_{mn}=\sum_{d=1}^{D}a^{d}_{mn}=\left[\sum_{d=1}^{D}\text{diag}(\mathbf{Q}_{:,d})\mathbf{P}_{d}\text{diag}(\mathbf{K}_{:,d})\right]_{mn} 	
	
(4)	


The positional matrix  \mathbf{P}_{d}  captures the relationship between all pairs  (m,n)  of timesteps that come from the positional index sequences  \mathcal{P}_{Q}=\{1,...,m,...,T_{Q}\} , associated with the query matrix  \mathbf{Q} , and  \mathcal{P}_{K}=\{1,...,n,...,T_{K}\} , associated with the key matrix  \mathbf{K} .
In this equation,  \mathbf{Q}_{:,d}/\mathbf{K}_{:,d}  extracts a  T_{Q}/T_{K} -dimensional vector containing the  d^{th}  dimension for all timesteps of the query/key matrix. To obtain approximate attention, SPE factorizes  \mathbf{P}_{d}  as:




	
 a_{mn}\approx\left[\sum_{d=1}^{D}\hbox to0.0pt{$\displaystyle\overbrace{\phantom{\text{diag}(\mathbf{Q}_{:,d})\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}}{\sqrt{R}}}}^{\mathbf{Q}^{\text{SFF}}}$\hss}\text{diag}(\mathbf{Q}_{:,d})\underbrace{\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}}{\sqrt{R}}\hbox to0.0pt{$\displaystyle\overbrace{\phantom{\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}{}^{\top}}{\sqrt{R}}\text{diag}(\mathbf{K}^{\top}_{:,d})}}^{\mathbf{K}^{\text{SFF}}}$\hss}\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}{}^{\top}}{\sqrt{R}}}_{\approx\mathbf{P}_{d}}\text{diag}(\mathbf{K}^{\top}_{:,d})\right]_{mn} 	
	
(5)	





	
 \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q/K}_{d}=\frac{\boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right)\text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)\mathbf{Z}_{d}}{\sqrt{2N_{f}}} 	
	
(6)	


The matrices  \mathbf{Q}^{\text{SFF}}  and  \mathbf{K}^{\text{SFF}}  combine content information ( \mathbf{Q} / \mathbf{K} ) with context information ( \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d} / \mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d} ), using Stochastic Fourier Features (SFF), and can be seen as PE-enriched versions of  \mathbf{Q}  and  \mathbf{K} .
The matrices  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}  and  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}  contain representations of the positional indices associated with the queries  \mathbf{Q}  and the keys  \mathbf{K} .
As shown in (6), these matrices
collect  R  feature realizations of index sequences  \mathcal{P}_{Q}  and  \mathcal{P}_{K} , which provide an approximation of the positional matrix  \mathbf{P}_{d} .
More precisely, in (6), the matrix  \boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right)  contains sinusoidal features for the index sequence  \mathcal{P}_{Q/K} , parameterized by  N_{f}  frequencies (collected in  \boldsymbol{f}_{d} ) and phase shifts (collected in  \boldsymbol{\theta}_{d} ). The diagonal matrix  \text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)  is used to apply gains to the sinusoidal features. The matrix  \mathbf{Z}_{d} , consists of i.i.d. entries from a zero-mean, unit-variance Gaussian distribution.
SPE goes one step beyond (5), by modifying it to:




	
 a_{mn}\approx\left[\Bigg(\underbrace{\sum_{d=1}^{D}\text{diag}(\mathbf{Q}_{:,d})\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}}{\sqrt{R}}}_{\mathbf{Q}^{\text{SFF}}_{c}}\Bigg)\Bigg(\underbrace{\sum_{d=1}^{D}\text{diag}(\mathbf{K}_{:,d})\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}{}}{\sqrt{R}}}_{\mathbf{K}^{\text{SFF}}_{c}}\Bigg)^{\top}\right]_{mn}\\
 	
	
(7)	


The assumption made here, as noted earlier [13], is that the cross-dimension terms in (5) are negligible, which allows the equivalence from (5) to (7) to hold. SPE applies the feature maps  \phi , used to approximate attention (3), to  \mathbf{Q}^{\text{SFF}}_{c}  and  \mathbf{K}^{\text{SFF}}_{c}  instead of  \mathbf{Q}  and  \mathbf{K} . Hence, SPE applies a pooling operation to the PE-enriched representations of  \mathbf{Q}  and  \mathbf{K}  before applying the attention feature maps  \phi  to them.






II-C Rotary Positional Encoding



Parallel to the developments around SPE and F-StrIPE, another efficient positional encoding method, called Rotary Positional Encoding (RoPE) [15], has emerged in recent times.
As its name suggests, RoPE is based on rotation matrices, unlike SPE and F-StrIPE, which are based on RFF.
More precisely, RoPE approximates PE-enriched attention by applying rotation matrices  \mathbf{\hat{\text{$\mathbf{P}$}}}^{Q}_{m}  and  \mathbf{\hat{\text{$\mathbf{P}$}}}^{K}_{n}  to query and key vectors  \mathbf{q}_{m}  and  \mathbf{k}_{n} :




	
 a_{mn}\approx\mathbf{q}_{m}\big(\mathbf{\hat{\text{$\mathbf{P}$}}}^{Q}_{m}\big)^{\top}\mathbf{\hat{\text{$\mathbf{P}$}}}^{K}_{n}\mathbf{k}_{n}^{\top} 	
	
(8)	


such that the rotations are parameterized by positions  m  (for the query) and  n  (for the key). The rotation matrices take a block diagonal form, given as:




	
 \mathbf{\hat{\text{$\mathbf{P}$}}}^{A}_{j}=\left[\begin{array}[]{ccccc}\mathbf{R}_{j}^{A}(1)&\cdots&0\\
\vdots&\ddots&\vdots\\
0&\cdots&\mathbf{R}_{j}^{A}(\frac{D}{2})\end{array}\right] 	
	
(9)	


where each  \mathbf{R}  is a  2\times 2  rotation matrix, given as:




	
 \mathbf{\hat{\text{$\mathbf{R}$}}}^{A}_{j}(i)=\left[\begin{array}[]{ccccc}\cos(f_{i}\mathcal{P}_{A}[j])&-\sin(f_{i}\mathcal{P}_{A}[j])\\
\sin(f_{i}\mathcal{P}_{A}[j])&\cos(f_{i}\mathcal{P}_{A}[j])\end{array}\right] 	
	
(10)	





As hinted in the introduction, RoPE has become tremendously popular, having been deployed in several 
  - rev_ev_6a648224413b3e74d29a59ef · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [16000, 24000): Large Language Models (LLMs), such as GPT-NeoX [24], Gemma [25], the LLaMa model family [26] and the PaLM model family [27].
With its integration into the PyTorch ecosystem, for example, it has become the PE method of choice for machine learning practitioners working with Transformers.
Several works have also dissected and improved on the properties of RoPE, such as its length generalization abilities [28, 29, 30, 31]. This line of work has lead to insights on its advantages, particularly from a mechanistic interpretability perspective [32].








III Methods



III-A F-StrIPE: Fast, Structure-informed Positional Encoding



SPE can be directly connected to kernel methods by noting that SPE is a noisy version of Random Fourier Features (RFF) [14]. The noise-free version of SPE, which directly uses RFF to encode musically-relevant structural information in positional encoding, is called F-StrIPE [12].




F-StrIPE reformulates SPE by making two changes. First, it reconceptualizes positional encoding as a flexible way to introduce domain-specific prior knowledge about the underlying data domain of interest. As can be seen in SPE (Section II-B), positional encoding depends on a sequence  \mathcal{P}=[p_{1},p_{2},...,p_{T}]  of positional indices. Instead of using time information, with  p_{i}=i , as is usually done in standard PE, F-StrIPE allows the use of multi-resolution structural labels, with  p_{i}=\mathbf{s}(i) , where  \mathbf{s}(i)  is a vector with  L  structural labels. Second, it modifies  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q/K}_{d}  by noting that the term  \mathbf{Z}_{d}\mathbf{Z}_{d}^{\top}/R=\widehat{\mathbf{C}}_{d}  appears in the approximation of  \mathbf{P}_{d}  by using Equations (5) and (6).  \widehat{\mathbf{C}}_{d}  acts as an empirical covariance matrix and its elements can be written as random variables, with  \alpha=\frac{1}{R}\sum_{i=1}^{R}\upsilon_{i}^{2}  on the diagonal and  \beta=\frac{1}{R}\sum_{i=1}^{R}\upsilon_{i}\nu_{i}  on the off-diagonals, where  \upsilon_{i}  and  \nu_{i}  are standard Gaussian random variables.
F-StrIPE operates in the limit of  R\to\infty , where the values of  \alpha  and  \beta  converge to  \alpha\to 1  and  \beta\to 0  and, as a consequence, the empirical covariance matrix  \widehat{\mathbf{C}}_{d}  converges to the theoretical covariance matrix  \mathbf{C}_{d}=\mathbf{I}_{2N_{f}} .
Thus, F-StrIPE takes the ideal case of  \mathbf{C}_{d} , where the approximation of  \mathbf{P}_{d}  simplifies to:




	
 \mathbf{P}_{d}[m,n]\approx\frac{1}{N_{f}}\sum_{\omega=1}^{N_{f}}\Lambda_{\omega}\cos\big(f_{\omega}(\mathcal{P}_{Q}[m]-\mathcal{P}_{K}[n])+\Theta_{\omega}\big) 	
	
(11)	


where  \Lambda_{\omega}  is the gain contributed by the matrices  \text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)  and  \Theta_{\omega}  is the phase-shift contributed by  \boldsymbol{\theta}^{Q}_{d}  and  \boldsymbol{\theta}^{K}_{d} . By adjusting the  \frac{1}{2}  scaling factor, coming from (6), F-StrIPE obtains an expression that contains a mean. Thus, F-StrIPE results in an approximation of  \mathbf{P}_{d}  (11) that is precisely the form used by RFF for approximating stationary, positive definite kernels, yielding a direct connection between positional encoding and kernel approximation.
Using this insight, F-StrIPE redesigns the positional feature matrices of (6) as:




	
 \mathbf{P}^{Q/K}_{d}=\boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right)\text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)/\sqrt{N_{f}} 	
	
(12)	


where the sinusoidal feature matrix  \boldsymbol{\Omega}  uses structure-aware positional indices as described earlier in this section.
With this, F-StrIPE can replace  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q/K}_{d}  by  \mathbf{P}^{Q/K}_{d} , yielding  \mathbf{Q}^{\text{RFF}}/\mathbf{K}^{\text{RFF}}  in place of  \mathbf{Q}^{\text{SFF}}/\mathbf{K}^{\text{SFF}}  for (5) and  \mathbf{Q}^{\text{RFF}}_{c}/\mathbf{K}^{\text{RFF}}_{c}  in place of  \mathbf{Q}^{\text{SFF}}_{c}/\mathbf{K}^{\text{SFF}}_{c}  for (7).
F-StrIPE inherits the pooling technique from SPE (7), leading to the attention feature maps  \phi  being applied to  \mathbf{Q}^{\text{RFF}}_{c}  and  \mathbf{K}^{\text{RFF}}_{c}  in place of  \mathbf{Q}  and  \mathbf{K} .






III-B Interpreting PE-enriched Attention through Kernels



At first glance, F-StrIPE and RoPE seem to be completely divergent forms of PE-enriched attention. However, as we will explain in the following sections, they can be jointly analyzed with kernel methods. It is indeed possible to reframe PE-enriched attention in the idiom of kernels by considering the canonical form of PE-enriched exact attention (4) presented in Section II-B, which gives us our first insight:




Proposition 1: Exact attention enriched with positional information (4) can be written as a Tensor Product Kernel [33]:




	
 a_{mn}^{d}=\mathcal{F}(q_{md},k_{nd})\times\mathcal{G}_{d}(p_{m},p_{n}) 	
	
(13)	


where  \mathcal{F}  is the linear kernel  \mathcal{F}(x,x^{\prime})=x\cdot x^{\prime}  applied to  q_{md}  and  k_{nd} , capturing content similarity, and  \mathcal{G}_{d}  is a kernel that depends on the form of  \mathbf{P}_{d}  and is applied to positional indices  p_{m}  and  p_{n} , capturing context similarity.
Changing the form and approximation of  \mathbf{P}_{d}  (4) and, consequently  \mathcal{G}_{d}  (13) changes the specific form of PE-enriched attention we admit. Thus, we can infer the properties of  a_{mn}  by decomposing it into its constituents  a^{d}_{mn}  and analyzing their properties, specifically by verifying the forms that  \mathcal{F}  and  \mathcal{G}_{d}  take.
We provide a sketch proof of Proposition 1 in the supplementary material.






III-C Comparing Rotation-based and RFF-based PEs



In this section, we will describe and compare RoPE and F-StrIPE in two ways.
First, we will characterize the nature of attention ( a_{mn} ) induced by each of these PE methods by studying the form of  \mathcal{G}_{d}  (Proposition 1) they use. Second, we will contrast these methods by reinterpreting PE-enriched attention as feature transforms applied to queries and keys.




For our first goal, we start with a characterization of RoPE through the lens of kernels. We can derive an expression using (8) and (10 for RoPE, which is as follows:




	
 \displaystyle a_{mn}\approx\sum_{d=1}^{D/2} 	
 \displaystyle\underbrace{(q_{m,2d-1}k_{n,2d-1}+q_{m,2d}k_{n,2d})}_{\mathcal{F}_{1}}\underbrace{\cos\Delta^{-}_{d}}_{\mathcal{G}_{d}^{(1)}}\hskip 5.69054pt+ 	
	


	
	
 \displaystyle\underbrace{(q_{m,2d-1}k_{n,2d}-q_{m,2d}k_{n,2d-1})}_{\mathcal{F}_{2}}\underbrace{\sin\Delta^{-}_{d}}_{\mathcal{G}_{d}^{(2)}} 	
	
(14)	


where we used pairs of dimensions as our unit of analysis and we set  \Delta^{-}_{d}=f_{d}(\mathcal{P}_{Q}[m]-\mathcal{P}_{K}[n]) .
We can see that RoPE captures content similarity using  \mathcal{F}_{1}  and  \mathcal{F}_{2}  and context similarity using  \mathcal{G}_{d}^{(1)}  and  \mathcal{G}_{d}^{(2)} . Since  \mathcal{F}_{2}  is not symmetric in its arguments,  \mathcal{F}_{2}  is not a positive definite kernel. As a result, in the case of RoPE,  a^{d}_{mn}  and, by extension,  a_{mn}  are also not positive definite kernels.




To compare this with F-StrIPE, we start by noting that the approximation of attention in F-StrIPE, using multiple frequencies for each dimension  d  (12), can be written as  a_{mn}\approx\sum_{d=1}^{D}q_{md}k_{nd}\mathbf{P}_{d}[m,n] ,
where we used  \mathbf{P}_{d}[m,n]  from (11).
Thus, the role of RFF is to obtain an approximation of  \mathbf{P}_{d} , using  N_{f}  frequencies for each dimension  d=1,...,D , which is then applied to  q_{md}k_{nd} .
In this way, multiple frequencies are used to approximate a PE-enriched version of the product  q_{md}k_{nd} .
 N_{f}>>1  would be necessary and desirable if we used fixed parameters for the random features [34]. However, since F-StrIPE is in the regim
  - rev_ev_fccdf5a446e1a56620ba5c99 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [24000, 32000): e of learnable parameters, we can directly learn the appropriate frequency, gain and offset for each dimension  d . Thus, we trade-off learning-free randomization with learning-dependent optimization. In the case of learnable frequencies, with  N_{f}=1 , we have:




	
 a_{mn}\approx\sum_{d=1}^{D}\underbrace{q_{md}k_{nd}}_{\mathcal{F}}\underbrace{\cos\Delta^{-}_{d}}_{\mathcal{G}_{d}} 	
	
(15)	


where we absorbed the learnable gains  \Lambda_{d}  into the optimization of  q_{dm}  and  k_{dn}  and set the phase-shifts  \Theta_{d}  to 0 in order to facilitate the comparison with RoPE. We call this method F-StrIPE1 because it uses a single learnable frequency for each dimension. Since both  \mathcal{F}  and  \mathcal{G}  are positive definite kernels in this case, (15) gives us a positive definite kernel for  a_{mn}^{d}  and  a_{mn} .




Note that, while a generalized framework of linearized relative positional encoding has been previously proposed [35], it fails to make a link between PE-enriched attention and kernels. For Proposition 1, we used the convention of treating a dimension  d  as our unit of analysis, but this can easily be extended to general units of analysis, such as collections of dimensions, such that the sum in (4) applies to such collections instead of individual dimensions. Indeed, as we saw, this is precisely what allows us to unify the analysis of RoPE and F-StrIPE.




We can further sharpen our understanding of the differences between rotation-based and RFF-based PEs by turning to our second goal and reframing PE-enriched attention as applying feature transforms to the query and key matrices. In this way, we can study the feature transforms induced by RoPE, on the one hand, and F-StrIPE1, on the other.




We begin by returning to a fact we briefly mentioned in Section III-A: F-StrIPE1 inherits the pooling operation from SPE. The implication is that, in order for F-StrIPE1 to use the form in (7) for approximating attention, similar to SPE, the cross-dimension terms must be negligible. To understand whether this assumption is valid for F-StrIPE1, we regard (5) and (7) as feature transforms. For (5), we can write the attention matrix  \left[\mathbf{A}\right]_{mn}=a_{mn}  as:




	
 \mathbf{A}\approx\begin{bmatrix}\mathcal{U}(\mathbf{q}_{1})\hskip 5.69054pt\cdots\hskip 5.69054pt\mathcal{U}(\mathbf{q}_{T_{Q}})\end{bmatrix}^{\top}\begin{bmatrix}\mathcal{U}(\mathbf{k}_{1})\hskip 5.69054pt\cdots\hskip 5.69054pt\mathcal{U}(\mathbf{k}_{T_{K}})\end{bmatrix} 	
	
(16)	


where  \mathcal{U}(\cdot)  is an unpooled feature transform, applied to both queries and keys, which can be written as:




	
 \mathcal{U}(\mathbf{a}_{i}):\mathbf{a}_{i}\mapsto\left[h(a_{i1})\oplus h(a_{i2})\oplus\cdots\oplus h(a_{iD})\right] 	
	
(17)	


Here, we used  \mathbf{a}_{i}  to stand in for  \mathbf{q}_{m}  and  \mathbf{k}_{n}  and  h  as a function that is applied independently to each unit of analysis, which, in this case, is a single dimension. Thus, each dimension of each query/key vector is transformed using  h(\cdot)  and concatenated together, with  \oplus  being the concatenation operation, to obtain  \mathcal{U}(\cdot) . The role of  h  is to transform PE-free queries and keys into PE-enriched queries and keys, equivalent to the role played by  \mathcal{G}  with respect to  \mathcal{F}  (Proposition 1).
In contrast to (5), for (7), we can write the attention matrix  \mathbf{A}  as:




	
 \mathbf{A}\approx\begin{bmatrix}\mathcal{C}(\mathbf{q}_{1})\hskip 5.69054pt\cdots\hskip 5.69054pt\mathcal{C}(\mathbf{q}_{T_{Q}})\end{bmatrix}\begin{bmatrix}\mathcal{C}(\mathbf{k}_{1})\hskip 5.69054pt\cdots\hskip 5.69054pt\mathcal{C}(\mathbf{k}_{T_{K}})\end{bmatrix}^{\top} 	
	
(18)	


where  \mathcal{C}(\cdot)  is a pooled feature transform:




	
 \mathcal{C}(\mathbf{a}_{i}):\mathbf{a}_{i}\mapsto\left[h(a_{i1})+h(a_{i2})+\cdots+h(a_{iD})\right] 	
	
(19)	


where components are added instead of being concatenated.




We can see that  \mathcal{U}(\mathbf{q}_{m})\mathcal{U}(\mathbf{k}_{n})^{\top}=\mathcal{C}(\mathbf{q}_{m})\mathcal{C}(\mathbf{k}_{n})^{\top}  only when the cross-dimension independence property is fulfilled, i.e.,  h(q_{md})h(k_{nd^{\prime}})\approx 0  for  d\neq d^{\prime} . In other words, this is precisely when (5) and (7) are equivalent.




Naturally, whether this property is met depends strongly on the nature of  h . For F-StrIPE1,  h  is given by:




	
 h(a_{id})=\begin{bmatrix}a_{id}\cos(f_{d}p_{i})&a_{id}\sin(f_{d}p_{i})\end{bmatrix} 	
	
(20)	


With some simple ideas from harmonic analysis, we can show that the cross-dimension independence property holds for F-StrIPE1, making it possible to use (7) with F-StrIPE1. A sketch proof is provided in the supplementary materials.




Having described the feature transform for F-StrIPE1, we turn to the feature transform corresponding to RoPE. This has already been described in the literature [15] as:




	
 \displaystyle\mathcal{U}(\mathbf{a}_{i}) 	
 \displaystyle:\mathbf{a}_{i}\mapsto\left[h(a_{i(1:2)})\oplus\cdots\oplus h(a_{i(D-1:D)})\right] 	
	
(21)	


	
 \displaystyle h(a_{i(d:d+1)}) 	
 \displaystyle=\begin{bmatrix}a_{i,d}\cos(f_{d}p_{i})-a_{i,d+1}\sin(f_{d}p_{i})\\
a_{i,d+1}\cos(f_{d}p_{i})+a_{i,d}\sin(f_{d}p_{i})\end{bmatrix}^{\top} 	
	
(22)	


where  h  is a function that is now applied independently to pairs of dimensions  (d,d+1) . Note that  \mathcal{U}(\mathbf{q}_{m})\mathcal{U}(\mathbf{k}_{n})^{\top}  gives us precisely the expected expression for  a_{mn}  with RoPE (8).




At this point, it is pertinent to observe that SPE and, by extension, F-StrIPE1 use pooling before applying  \phi  (7) to approximate downstream linear attention. However, it is possible to directly apply  \phi  without pooling while maintaining linear computational complexity by using (5) through its representation as an unpooled feature transform (16). The advantage of working directly with (5) is that it can allow us to use functions  h  where the cross-dimension independence property is not met. The drawback is that we introduce many more dimensions downstream for approximating linear attention with  \phi . In fact, in contrast with F-StrIPE1, which is able to use (7) and a pooled feature transform for approximating attention, RoPE directly works with (5) and an unpooled feature transform.




To summarize, we showed in this section that RoPE and F-StrIPE1 can be comparatively understood via two perspectives:


1. 

Using kernel methods: F-StrIPE1 induces a positive definite kernel for attention, whereas RoPE induces a non-positive definite kernel.




2. 

Rethinking attention as feature transforms: F-StrIPE1 possesses the cross-dimension independence property, which allows pooling before applying  \phi . On the other hand, RoPE does not have this property and directly uses  \phi  without pooling.





Perspective (2) also allows us to conclude that, in fact, it is not necessary to apply pooling in order to use downstream linear attention (7). Rather,  \phi  can directly be used without pooling (5), as done in RoPE.






III-D RoPEPool: Gaining expressivity using simple operations



Since RoPE does not possess the cross-dimension independence property, additional expressivity can be obtained through the cross-dimension interactions by combining RoPE’s  h  function (22) with a pooled feature transform (19) to compute  a_{mn} . With this, we can explore how expressive functions  h  can be leveraged to produce rich interactions between content and context by swapping concatenation for simple operations, such as addition.
We then obtain the following expression for attention, analogous to RoPE (14) and F-StrIPE1 (15):




	
 \displaystyle a_{mn}\approx\sum_{d=1}^{D/2}\Big\{ 	
 \displaystyle(q_{m,2d-1}k_{n,2d-1}+q_{m,2d}k_{n,2d})\cos\Delta^{-}\hskip 2.84526pt+ 	
	


	
	
 \displaystyle(q_{m,2d-1}k_{n,2d}-q_{m,2d}k_{n,2d-1})\sin\Delta^{-}\hskip 2.84526pt+ 	
	


	
	
 \displaystyle(q_{m,2d-1}k_{n,2d-1}-q_{m,2d}k_{n,2d})\si
  - rev_ev_5de2ec80455be50a8d97d5f4 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [32000, 40000): n\Delta^{+}\hskip 2.84526pt+ 	
	


	
	
 \displaystyle(q_{m,2d-1}k_{n,2d}+q_{m,2d}k_{n,2d-1})\cos\Delta^{+}\Big\} 	
	
(23)	


where we used  \Delta^{+}=f_{d}(\mathcal{P}_{Q}[m]+\mathcal{P}_{K}[n]) .
Similar to our analysis for RoPE and F-StrIPE1, the above equation induces a form of PE-enriched attention that is a non-pd kernel.
Further, in contrast to F-StrIPE1 and RoPE, (23) depends not only on the lag between positional indices but also their sum. Thus, the cross-dimension interactions, obtained by using a pooled feature transform on RoPE’s  h , lead to a richer contextual representation in attention by introducing asymmetry. Since this new method is obtained by a simple pooling operation on RoPE, we call it RoPEPool.




So far, we have focused on distinguishing between different PE methods in rather formal terms, for example, by locating these methods within different kernel families. In the next section, we will combine this with an interpretive approach to compare their expressivities by, first, introducing some simplifications to (14), (15) and (23) to make our comparisons clearer, and second, shedding light on the benefits of the asymmetrical context information used by RoPEPool.






III-E A Simplified Analysis of F-StrIPE1, RoPE and RoPEPool



To study how content and context interact under different PE methods, we start by making some mild assumptions about the query vectors  \mathbf{q}_{m}  and key vectors  \mathbf{k}_{n} .
We first assume that our basic unit of analysis is 2-dimensional chunks of the query and key vectors, given as  \mathbf{q}_{m,2d-1:2d}  and  \mathbf{k}_{n,2d-1:2d} . This does not change anything for RoPE and RoPEPool, but it unifies pairs of dimensions in F-StrIPE1 (15) under a single approximation of  \mathcal{G}_{d} . Further, we assume that each 2-dimensional chunk has a Euclidean norm of 1.
Then, since we can write the coordinates of any 2D unit-norm vector  \mathbf{v}  as  \left[\cos\psi_{v},\sin\psi_{v}\right] , where  \psi_{v}  is the angle that  \mathbf{v}  makes with the X-axis, we can think of these chunks solely in terms of their angular representations.




With this, we can first rewrite (14) for RoPE as:




	
 a_{mn}\approx\sum_{d=1}^{D/2}\cos\big((\psi_{q}^{d}-\psi_{k}^{d})+f_{d}(\xi_{m}^{d}-\xi_{n}^{d})\big) 	
	
(24)	


Here,  \psi_{q}^{d}  and  \psi_{k}^{d}  are the angles made by  \mathbf{q}_{m,2d-1:2d}  and  \mathbf{k}_{n,2d-1:2d}  with the X-axis, whereas  \xi_{m}^{d}  and  \xi_{n}^{d}  are the angular representations of  \mathcal{P}_{Q}[m]  and  \mathcal{P}_{K}[n]  in radians. The frequency parameter  f_{d}  varies between 0 and 1 and controls the contribution of contextual information to attention.




Similarly, we can rewrite (15) for F-StrIPE1 as:




	
 a_{mn}\approx\sum_{d=1}^{D/2}\cos\big(\psi_{q}^{d}-\psi_{k}^{d}\big)\cos\big(f_{d}(\xi_{m}^{d}-\xi_{n}^{d})\big) 	
	
(25)	


and, for RoPEPool, we can rewrite (23) as:




	
 a_{mn}\approx\sum_{d=1}^{D/2}2\cos\big(\psi_{q}^{d}+f_{d}\xi_{m}^{d}-\frac{\pi}{4}\big)\cos\big(\psi_{k}^{d}+f_{d}\xi_{n}^{d}-\frac{\pi}{4}\big) 	
	
(26)	


We give the derivations of (24), (25) and (26) in the supplementary materials.
We can comment on the expressivity of PE-enriched attention by studying the relationship between content ( \psi_{q}^{d},\psi_{k}^{d} ) and context ( \xi_{m}^{d},\xi_{n}^{d} ) in these three equations.




RoPE (24) leads to a linear interaction between content and context.
F-StrIPE1 (25) separates content and context information and models their interaction through an AND gate-like mechanism. A high score is only achieved when both the content and context of the query and the key match.




What we can notice about (24) and (25) is that both RoPE and F-StrIPE1 model the contribution of positional information to the input in complementary ways. RoPE does this by using a phase-shift and F-StrIPE1 does this by using a gain.
In contrast, RoPEPool mixes the input-based and position-based information for the query and key, instead of keeping them separate. Thus, this interaction depends not only on the difference in content and context, as was the case for RoPE (24) and F-StrIPE1 (25), but also on the identity of the content and context information. As hinted earlier, this introduces asymmetry into the picture, giving a richer interaction between content and context.



 Refer to caption 
Fig. 2: Generating a toy dataset to study the characteristics of different positional encoding methods for the  D=2  setting


To further clarify these ideas, we simulate a simple toy example with a minimal setting of  D=2  for (24), (25) and (26).
We devise a synthetic dataset by choosing  N  context angles,  C_{1},C_{2},...,C_{N} , distributed evenly over the interval  (0,\pi) . Each  C_{i}  specifies the mean of a Gaussian distribution  \mathcal{D}_{i}  that generates the samples of the  i^{th}  context, as shown in Fig. 2, where we set  N=5 . We create a dataset of  P  points  \{\mathbf{x}_{1},\mathbf{x}_{2},...,\mathbf{x}_{P} }, where each  \mathbf{x}_{j}  is naturally associated with an angular coordinate  \psi_{j}  that has been generated from one of the  N  Gaussians as  \psi_{j}\sim\mathcal{N}(C_{k},\sigma^{2}),k\in\{1,...,N\} . Further,  \mathbf{x}_{j}  is also associated with  C_{k} , the mean of the distribution it was generated from. Thus, for each point  \mathbf{x}_{j} ,  \psi_{j}  defines its content, capturing low-level, high-frequency information, and  \xi_{j}=C_{k}  defines its context, capturing high-level, low-frequency information.




We designate one of the  P  points as our ‘query’  \mathbf{x}_{q} , which we mark with a star symbol in Fig. 2. We are interested in measuring the score or similarity, given by  a_{qj} , between  \mathbf{x}_{q}  and all the points in our dataset, using (24), (25) and (26). We show the results in Fig. 3. The query  \mathbf{x}_{q}  is marked with a star on the X-axis and we indicate which datapoints belong to the same context as  \mathbf{x}_{q}  (marked in blue; we call these same-context keys in our discussion below) and which datapoints belong to a different context (marked in green; we call these different-context keys).



 Refer to caption 
Fig. 3: Different PE methods exhibit different trade-offs between content and context


We observe that F-StrIPE1 exhibits attention values that are weakly modulated by  f  and strongly modulated by the interaction between content and context. Discriminability between same-context keys and different-context keys with respect to the query remains robust for the full range of  f  values. As discussed earlier, high values are achieved only when both the content and context of the key match those of the query, which can be seen clearly in Fig. 3.
For RoPE, this discriminability weakens as positional information starts to have an influence on attention, i.e., as  f  increases.
Thus, even though RoPE and F-StrIPE1 share the same expressivity, increasing positional information effectively blurs the differences between the query and keys for RoPE, which is not the case for F-StrIPE1.




RoPEPool, on the other hand, exhibits an entirely different kind of behaviour to F-StrIPE1 and RoPE.
For a fixed value of  f , RoPEPool potentiates the scores of the keys in one  \psi_{j}  range and depresses the scores of the keys under another  \psi_{j}  range. As  f  changes, these ranges also change. Thus, depending on the value of  f , which we set to be learnable, RoPEPool can select a set of potentiated keys where the high scores concentrate and a set of depressed keys where the low scores concentrate. This is unlike RoPE and F-StrIPE1, where the highest scores are always concentrated in the same-context keys. Furthermore, due to the left-right asymmetricity of the heatmap of RoPEPool, keys at a distance of  -\theta  from the query get a different score than keys at a distance of  +\theta . This is starkly different from RoPE and F-StrIPE1, where both these sets of keys get the same 
  - rev_ev_55e635c624ac4b3d58389055 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [40000, 48000): score for all values of  f . This allows us to model causality with RoPEPool, which is a particularly salient feature in temporal sequences, such as musical signals.




Our analysis suggests that, in terms of expressivity, RoPE is the least expressive and RoPEPool is the most expressive, with F-StrIPE1 occupying the middle rank. We hypothesize that RoPEPool should perform the best among these three methods on problems that require asymmetric, causal information.








IV Experiments



IV-A Dataset and Input Representation



We use the Chinese POP909 dataset [36] for our experiments. Each MIDI file in this dataset contains 3 tracks: melody, bridge and piano. The bridge acts as a second melody track, supporting the development of the themes in the melody track. The piano track contains polyphonic accompaniment to the melody and bridge tracks. Each file is also paired with fine-grained multi-resolution structural annotations [37]. For this paper, following previous findings [12], we only use chord annotations for structural information, which uses a resolution of quarter-note. We use the POP909 alignment dataset [6] to correctly sync the structural labels with the input.
We work with the MIDI data in the form of binary pianorolls  \mathbf{X}\in\mathbb{B}^{(n_{\text{tracks}}\times 128)\times n_{\text{time}}},\mathbb{B}=\{0,1\} , where  n_{\text{tracks}}  is the number of tracks and  n_{\text{time}}  is the number of timesteps in the pianoroll. The POP909 dataset has approximately 400 unique chords. For each chord, we have access to two types of information: the scalar root note and the 12-dimensional chroma vector, which indicates the pitches that make up the chord. We investigate both token-based and vector-based representations of this information, as we will describe in later sections.






IV-B Task: Melody Harmonization



As input, the model is given the melody and bridge tracks  \big[\mathbf{x}_{n}\in\mathbb{B}^{(n_{\text{tracks}}-1)\times 128}\big] , with  n\in\{1,...,n_{\text{time}}\} . As output, the model produces all three tracks  \big[\mathbf{y}_{n}\in\mathbb{B}^{n_{\text{tracks}}\times 128}\big] . Note that, here, we are in an extreme parallel decoding regime, where we require our model to produce the full accompaniment track at once and do not allow our model to autoregressively condition later predictions on earlier predictions.
We train our models on sequences of length 16 bars. We test two settings: the in-domain setting, with sequences of length 16 bars, and the length generalization setting, with sequences of length 64 bars.






IV-C Model and Training



We use a 2-layer causal encoder Transformer with 4 heads and 512 model dimension. We train for 15 epochs with a batch size of 8, gradient clipping and curriculum learning [38]. We use two learning rate schedulers: a linear warmup, applied for the first three epochs, and a decay, applied for each epoch.
We do a grid-search for two hyperparameters: learning rate (choices:  \{1,5,10\}\times 0.0001 ) and post-processing binarization strategy [6] (choices: thresholding, thresholding with merge). The first binarization strategy uses a fixed threshold on the logits to obtain binarized outputs. The second binarization strategy, first, uses a fixed threshold to binarize the logits and, second, allows the gap between two binarized notes to be filled when this gap is less than a minimum distance.






IV-D Types of Contextual Information



To understand how context influences model performance, we represent positional information in several ways, varying how much local versus global information the context contains.




To encode fully local information, we use time (TIME). Since each time-step is assigned a unique token, this representation assumes all inputs in a sample are independent.




To encode fully global information, we use binary chroma chord vectors (BIN), which contain ones for the notes that occur in a chord and zeros for those that don’t. This accounts for the harmonic content of each chord, allowing us to identify repetitions of harmonically-similar chords across different samples at the level of the dataset.




Between these two extremities, we use two blended chord representations, which meld together local and global information. The first is repetition-based chord tokens (REP). Here, we first represent each chord as a unique token, taking into account both its root note and chroma vector. Then, to reduce the number of tokens and focus on repetitions within samples, we re-number the tokens in each sample based on their numerical order. The second is key-matched chord tokens (KEY). Here, we use the fact that the POP909 dataset provides the key of each song. Using this, we ‘normalize’ each chord with respect to its song’s key, mapping the chord to its counterpart in either the C:major scale or the C:minor scale. For example, the E:minor chord in D:major scale is mapped to the D:minor chord in C:major scale. Thus, we focus on the function of each chord across samples, while blurring harmonic correlations between chords and a song’s pitches.




It is worth noting that we selected three hand-designed representations, based in concepts from music theory, to simplify our experiments, but optimization-based representations [39] can also be used with the PE methods studied in this paper.






IV-E Baselines



To construct baselines for each type of contextual information described above, we investigate three variants of RoPE. The first variant, RoPE(A), is the standard method from literature [15], where the frequencies are fixed, following an exponential distribution, and all heads contain the same frequencies. The second variant, RoPE(B), modifies RoPE(A) by allowing different heads to have different frequencies. The third variant, RoPE(C), builds on RoPE(B) by allowing frequencies to be learned as parameters.
For each contextual information type, we choose the RoPE variant that performs the best.
Thereafter, we compare these chosen RoPE baselines with F-StrIPE1 and RoPEPool for each context type. For F-StrIPE1 and RoPEPool, we use a system analogous to RoPE(C), where heads have different, learnable frequencies.






IV-F Evaluation



Following existing work [6, 12], we choose four objective metrics from the literature to compare the ground truth and the generated music. Each focuses on one axis of musical quality.




We use the Self-Similarity Matrix Distance (SSMD) [40] to evaluate large-scale and small-scale structural properties. We compute chroma onset vectors, giving the number of onsets per chroma per half-measure, for the target and the prediction. For each chroma onset vector, we calculate its self-similarity matrix (SSM) by taking pairwise cosine similarities between all elements. We take the absolute difference between the target’s SSM and the prediction’s SSM, giving us a matrix with entries varying between 0 and 2. The SSMD is the mean of this matrix, linearly scaled to vary between 0 and 100.




We use Chroma Similarity (CS) [40] to measure melodic consistency. The harmonic match between each half-measure in the target and its counterpart in the prediction is the cosine similarity between their corresponding chroma onset vectors, derived as described above. The mean of these cosine similarities, varying between -1 and 1, is linearly scaled to vary between -100 and 100, and this gives us the CS.




We use Grooving pattern Similarity (GS) [2] to assess rhythmic consistency. The grooving pattern of a pianoroll is a vector that encodes a 1 for the quarter-notes where onsets occur and 0 for those where no onsets occur. The XOR function is applied to the grooving patterns of the target and the prediction, after which we take the mean of the resulting vector, giving us a number between 0 and 1. We linearly scale this to vary from 0 to 100, giving us the GS.




To estimate polyphonicity, we use Note Density Distance (NDD) [6, 41]. For each  16^{\text{th}}
  - rev_ev_ef7ddb2af6be1ef0fb5ebc81 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [48000, 56000):  -note of the target and prediction, we calculate the total number of pitches that occur. The NDD is the average percentage of missing pitches in the prediction, with the number of pitches in the target giving us the maximum possible value. It varies between 0 and 100.




Note that all four metrics are scale-invariant to sequence length, making the results from the in-domain and length generalization scenarios comparable with each other.








V Results






Context type	
Mutual information with data distribution (in nats)	


TIME	
0.0085	


REP	
0.0436	


KEY	
0.0476	


BIN	
1.0075	



TABLE I: Mutual information between content and context


In Table II, we first present the results on the three variants of RoPE described in Section IV-E. From these, we select the RoPE baseline with the best performance for each context type and compare this with F-StrIPE1 and RoPEPool. These results are shown in Table III.




For each PE method in both tables, we train models using five seeds and report the mean and standard deviation for each metric.
For Table III, we underline the PE method with the best mean score for each context type. However, we check if there is a statistically significant difference between the underlined method and other methods within the same context by using two-sided t-tests [42]. For a pair of PE methods, we first use a Levene test [43] to check whether the pair of score distributions have the same variance. If this is the case, we use Student’s t-test to make the comparison, and, if not, we use Welch’s t-test [44]. We use a  \ast  with the underlined score to indicate that there is a significant difference ( p<0.05 ) between the best (underlined) mean score and the next-best mean score. If we do not find any significant difference in this comparison, we use a  \dagger  to indicate that there is a statistically significant difference between the best mean score and the third-best mean score. This is to gain a fine-grained understanding on how different PE methods perform relative to each other within a given context.
In Table III, we additionally also highlight the best PE method among the different underlined PE methods in bold in order to indicate which combination of context and PE is optimal.




V-A Ordering Context Type by Information Content



Before we describe the results in Tables II and III, let us formalize the notion of ‘local versus global’ with regards to context type, which we introduced in Section IV-D. To do this, we calculate the mutual information (or MI score) between the distribution of positional information and the data distribution. We convert the binary pianorolls into an array of individual pitches and match each pitch with its corresponding positional index, which changes depending on the context type and the timestep in which the pitch occurs in the pianoroll. Then, we calculate the MI score between the input, represented as pitches, and their positions. We report this score for each context type in Table I. Intuitively, the mutual information between these two distributions measures how well we can predict one from the other. We expect that a higher MI score makes it easier for the model to learn the data distribution by leveraging contextual information via positional encoding.








Configuration	
Train = 16 bars; Test = 16 bars	
Train = 16 bars; Test = 64 bars	


CS	
SSMD	
GS	
NDD	
CS	
SSMD	
GS	
NDD	


 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	


Time	




RoPE(A)	
2.44 ± 0.06	
14.65 ± 0.0	
7.46 ± 0.05	
94.1 ± 0.04	
5.83 ± 3.27	
13.8 ± 0.0	
18.27 ± 9.1	
91.79 ± 0.84	


RoPE(B)	
1.61 ± 0.74	
14.66 ± 0.01	
6.72 ± 0.71	
94.38 ± 0.27	
2.23 ± 0.09	
13.8 ± 0.0	
8.44 ± 0.21	
92.72 ± 0.03	


RoPE(C)	
4.5 ± 4.16	
14.65 ± 0.02	
10.42 ± 5.32	
93.82 ± 1.01	
9.1 ± 0.49†	
13.79 ± 0.0∗	
26.78 ± 1.19†	
91.26 ± 0.2†	


Repetition-based chord tokens	


RoPE(A)	
5.42 ± 5.51	
14.61 ± 0.06	
10.89 ± 6.65	
92.75 ± 2.27	
15.42 ± 1.18	
13.67 ± 0.01	
42.4 ± 3.23	
86.77 ± 0.92	


RoPE(B)	
18.37 ± 1.11∗	
14.36 ± 0.03∗	
25.63 ± 1.76∗	
86.13 ± 0.57∗	
18.17 ± 1.92∗	
13.46 ± 0.02∗	
49.56 ± 3.12∗	
82.9 ± 0.54∗	


RoPE(C)	
4.59 ± 5.16	
14.59 ± 0.11	
9.76 ± 5.6	
92.84 ± 2.57	
9.46 ± 7.28	
13.62 ± 0.15	
27.27 ± 20.17	
88.35 ± 4.06	


Key-matched chord tokens	


RoPE(A)	
11.05 ± 5.62	
14.49 ± 0.09	
16.89 ± 6.59	
89.64 ± 2.56	
14.59 ± 5.24	
13.63 ± 0.08	
39.02 ± 12.34	
86.82 ± 2.35	


RoPE(B)	
11.85 ± 4.6	
14.5 ± 0.07	
18.49 ± 5.52	
89.85 ± 1.99	
16.2 ± 2.21	
13.63 ± 0.01	
43.67 ± 3.95	
85.87 ± 0.39	


RoPE(C)	
12.03 ± 4.51	
14.49 ± 0.07	
18.57 ± 5.37	
89.87 ± 1.93	
15.84 ± 1.09	
13.62 ± 0.02	
42.04 ± 2.65	
86.68 ± 0.85	


Binary chroma vectors	


RoPE(A)	
1.81 ± 0.34	
14.64 ± 0.01	
6.76 ± 0.35	
94.3 ± 0.14	
10.04 ± 4.21	
13.74 ± 0.02	
30.39 ± 11.72	
89.44 ± 1.69	


RoPE(B)	
1.9 ± 0.18	
14.66 ± 0.01	
7.07 ± 0.18	
94.29 ± 0.07	
3.51 ± 2.56	
13.8 ± 0.0	
11.93 ± 7.12	
92.31 ± 0.73	


RoPE(C)	
22.14 ± 0.56∗	
13.98 ± 0.01∗	
26.45 ± 0.52∗	
79.25 ± 0.29∗	
26.27 ± 0.44∗	
13.13 ± 0.01∗	
66.81 ± 0.6∗	
75.02 ± 0.34∗	





TABLE II: Comparing different RoPE baselines (Section IV-E) using different contexts (Section IV-D)






Configuration	
Train = 16 bars; Test = 16 bars	
Train = 16 bars; Test = 64 bars	


CS	
SSMD	
GS	
NDD	
CS	
SSMD	
GS	
NDD	


 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	


Time	


RoPE(C)	
4.5 ± 4.16	
14.65 ± 0.02	
10.42 ± 5.32	
93.82 ± 1.01	
9.1 ± 0.49∗	
13.79 ± 0.0	
26.78 ± 1.19∗	
91.26 ± 0.2	


F-StrIPE1	
6.01 ± 2.67	
14.64 ± 0.02	
11.9 ± 3.24	
93.2 ± 0.76	
6.68 ± 1.12	
13.79 ± 0.0	
20.67 ± 2.59	
91.4 ± 0.21	


RoPEPool	
2.49 ± 2.64	
14.66 ± 0.01	
7.79 ± 3.32	
94.28 ± 0.68	
7.23 ± 0.62	
13.79 ± 0.0∗	
22.13 ± 1.65	
91.18 ± 0.2	


Repetition-based chord tokens	


RoPE(B)	
18.37 ± 1.11†	
14.36 ± 0.03†	
25.63 ± 1.76†	
86.13 ± 0.57†	
18.17 ± 1.92∗	
13.46 ± 0.02∗	
49.56 ± 3.12∗	
82.9 ± 0.54∗	


F-StrIPE1	
17.71 ± 0.97	
14.37 ± 0.03	
24.82 ± 1.22	
86.81 ± 0.71	
13.85 ± 1.18	
13.59 ± 0.03	
37.66 ± 1.93	
86.47 ± 0.66	


RoPEPool	
14.23 ± 1.13	
14.47 ± 0.02	
20.87 ± 1.86	
88.81 ± 0.29	
11.67 ± 0.58	
13.7 ± 0.01	
34.11 ± 1.12	
88.04 ± 0.52	


Key-matched chord tokens	


RoPE(C)	
12.03 ± 4.51	
14.49 ± 0.07	
18.57 ± 5.37	
89.87 ± 1.93	
15.84 ± 1.09	
13.62 ± 0.02	
42.04 ± 2.65	
86.68 ± 0.85	


F-StrIPE1	
19.73 ± 0.4	
14.1 ± 0.02∗	
24.08 ± 0.48	
81.41 ± 0.27†	
23.6 ± 0.51†	
13.2 ± 0.05†	
60.87 ± 1.28†	
77.47 ± 0.35†	


RoPEPool	
21.05 ± 1.22†	
14.18 ± 0.06	
26.05 ± 1.53∗	
82.46 ± 0.96	
23.11 ± 1.43	
13.28 ± 0.09	
59.74 ± 2.46	
78.69 ± 1.37	


Binary chroma vectors	


RoPE(C)	
22.14 ± 0.56	
13.98 ± 0.01	
26.45 ± 0.52	
79.25 ± 0.29	
26.27 ± 0.44	
13.13 ± 0.01	
66.81 ± 0.6	
75.02 ± 0.34	


F-StrIPE1	
24.91 ± 0.35	
13.73 ± 0.03†	
28.19 ± 0.31	
77.15 ± 0.33	
28.3 ± 0.81	
12.95 ± 0.04†	
71.35 ± 0.99	
73.97 ± 0.48	


RoPEPool	
25.83 ± 1.02†	
13.74 ± 0.07	
29.11 ± 0.97†	
76.73 ± 1.09†	
28.6 ± 0.8†	
12.99 ± 0.06	
72.56 ± 1.54†	
73.77 ± 1.23	





TABLE III: Comparing different PE methods using different contexts. We chose the best RoPE baseline from Table II to compare against F-StrIPE1 and RoPEPool




V-B Comparing PE Methods within Context Types



For each context type, we first describe the results for selecting a RoPE baseline. Then, we compare the results of the chosen RoPE baseline with those of the other PE methods.




For Table II, in the in-domain setting, we see statistically significant results for two context types, namely, REP and BIN. In the length generalization setting, we see this for three context types, namely TIME, REP and BIN. For REP, RoPE(B) performs the best and, for BIN, RoPE(C) performs the best, in both settings. For TIME, RoPE(C) performs the best, particularly in the length generalization setting. Finally, for KEY, there is no statistically significant difference between the different PE methods, with RoPE(B) or RoPE(C) achieving the best mean score in most metrics for both settings.




Sim
  - rev_ev_5e1ac542a7b1b03e72da1763 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [56000, 64000): ilar to Table II, TIME in Table III does not have statistically significant results in the in-domain scenario, but has statistically significant results in the length generalization scenario. Similarly, for KEY, F-StrIPE1 and RoPEPool jointly perform best, although, unlike Table II, the difference with RoPE is statistically significant. In REP, RoPE(B) continues its win from Table II and outperforms the other PE methods. For BIN, RoPEPool performs the best, with F-StrIPE1 showing similar performance with a slightly worse mean score.






V-C Utility of Structural Information



In Table III, on comparing the best PE methods from each context, we find that BIN, encoding global musically-relevant information, performs the best, and TIME performs the worst, with the blended representations, namely, REP and KEY, occupying the middle ranks. In both the in-domain and length generalization scenarios, KEY enables higher performance than REP, although the difference between the two is not significant for GS in the in-domain setting ( p>0.5 ).






V-D Length Generalization



In Table III, with the exception of RoPE applied to REP, all methods and context types lead to an amelioration of scores from the in-domain scenario to the length generalization scenario, which is particularly dramatic for GS in BIN. Testing on out-of-domain samples tends to augment the score differences between various PE methods, especially for GS.








VI Discussion



VI-A Explaining the Success of Structural Positional Encoding with Mutual Information



Table I formalizes our intuition that TIME contains no information about connections within a sample, since it assumes that all time-steps are contextually independent, while REP, KEY and BIN introduce progressively stronger contextual information about the input distribution. Note that even though KEY has a higher MI score than REP, they both fall within the same order of magnitude. We contrast this with the comparison between TIME, REP/KEY and BIN, which lead to MI scores at increasing orders of magnitude. This captures the intuition that moving from local to blended to global information in context leads to fundamental changes in what additional insight can be gained with respect to the input distribution, whereas moving within the same informational regime (e.g., REP to KEY) introduces subtler interactions.




By combining our observations from Sections V-A and V-C, we argue that this is precisely what makes task-specific priors, such as structural information, better than generic priors, such as time information, in positional encoding. This point is further strengthened by the fact that the ranking in MI scores (Table I) matches precisely the ranking in performance with respect to context (Table III). These findings could also explain how and why harnessing information about the structural properties of data has been found to aid learnability and improve performance in other generative architectures such as diffusion models, both with synthetic [45] and real data [46].




Having translated our intuitions into a quantitative form, we can now analyze the empirical results from Tables II and III in further detail while bearing these ideas in mind.






VI-B A Phenomenological Perspective on Performance vis-á-vis Information Content



As presented in Section V-B, the impact of context on performance has two facets: the relative performance of different PE methods (i.e., which method performs best) and the difference between these methods (i.e., is the best performance significantly different from the others). To disentangle them, we can plot the in-domain performance of each PE method on each metric from Table III against the MI scores from Table I. The results are displayed in Fig. 4.



 Refer to caption 
Fig. 4: Performance as a function of how much information about the data distribution is contained in the positional information; drawn from the in-domain results in Table III


First, this plot, along with Table III, suggests the existence of a transition from no differentiation between PE methods, in the no-information setting (TIME), to simpler PE methods performing better than more complex PE methods, in limited-information scenarios (REP and KEY), to more complex PE methods performing better than simpler PE methods, in high-information scenarios (BIN).
Thus, as contextual information in PE increases, there is also the emergence of differentiation between PE methods.
We can see this in Fig. 4 by comparing TIME, where the different PE methods largely overlap, with other context types, where the PE methods develop distinct distributions.
Second, it shows that the mutual information between data and its positional representation correlates strongly with performance, adding further evidence to our analysis in Section VI-A. The more information that is encoded about the input distribution with positional encoding, the better is the performance of the model. Finally, it shows that imperfect mutual information (REP/KEY) leads to a large spread of results. This region of positional information is defined by large error bars and a wide range of mean scores.




These observations enable us to characterize the interaction between context type and comparative performance of PEs using two interrelated phenomena. First, increasing the relevance of positional information with respect to the input diversifies performance, such that differences between PEs become more evident as the context distribution starts to encode more information about the content distribution. This indicates that empirical works comparing different PE methods might see none or highly dampened differences in the performance of different PEs, not due to the PE’s inherent properties, but because the PE does not encode enough information, for example, in the typical case where TIME is used.
Second, there exists an intermediary stage of relevance, with imperfect mutual information between the positions and the input, that exhibits a large variance in performance among the different PE methods. This indicates that, under imperfect structural information, performance is highly initialization-dependent and optimization in such cases might be unstable. This might also explain why, for example, on REP, RoPE(B) does better than RoPE(C) in Table II and better than F-StrIPE1 and RoPEPool in Table III.








VII Conclusion



In this paper, we compared two families of efficient positional encoding methods: those based on Random Fourier Features and those based on rotation matrices. We began by unifying these families under a common framework of PE-enriched attention, which we also used to develop a novel PE called RoPEPool. With a toy example, we studied the expressiveness of RoPE, F-StrIPE1 and RoPEPool and showed that, unlike RoPE and F-StrIPE1, RoPEPool can extract causal relationships from temporal sequences.
To assess the validity of our ideas, we used melody harmonization, a symbolic music generation task.
We also varied the type and representation of positional information used, ordering them by how much they tell us about the structure of the data. We found that combining RoPEPool with highly-informative structural information performs the best, matching our conclusions from the toy example.
We went beyond these task-specific findings to clarify the role of information about data structure in PE. We used the mutual information between the content distribution (via the input) and the context distribution (via the PE) to explain why rich contexts aid learnability. We provided a phenomenological account of how the performance of different PEs varies as context information increases, enriching our comparative study.






Acknowledgements



We thank Emmanouil Benetos for helpful discussions around variations of chord representations.






References



      
[1]

J. Kaplan, S. McCandlish, T. Henighan, T. B. Brown, B. Chess, R. Child,
S. Gray, A. Radford, J. W
  - rev_ev_0ee41ec41c85f7f16c15349e · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [64000, 72000): u, and D. Amodei, “Scaling laws for neural language
models,” arXiv, 2020. [Online]. Available:
https://arxiv.org/abs/2001.08361



      
[2]

S. Wu and Y. Yang, “The Jazz Transformer on the Front Line:
Exploring the Shortcomings of AI-composed Music through
Quantitative Measures,” Conference of the International Society
for Music Information Retrieval (ISMIR), 2020.



      
[3]

S. Ji, X. Yang, and J. Luo, “A survey on deep learning for symbolic music
generation: Representations, algorithms, evaluations, and challenges,”
ACM Computing Surveys, vol. 56, no. 1, 2023.



      
[4]

G. Richard, V. Lostanlen, Y.-H. Yang, and M. Müller, “Model-based deep
learning for music information research: Leveraging diverse knowledge sources
to enhance explainability, controllability, and resource efficiency,”
IEEE Signal Processing Magazine, vol. 41, no. 6, pp. 51–59, 2024.



      
[5]

K. Bhandari and S. Colton, “Motifs, Phrases, and Beyond: The Modelling
of Structure in Symbolic Music Generation,” International
Conference on Computational Intelligence in Music, Sound, Art and Design,
2024.



      
[6]

M. Agarwal, C. Wang, and G. Richard, “Structure-Informed Positional
Encoding for Music Generation,” International Conference on
Acoustics, Speech and Signal Processing (ICASSP), 2024.



      
[7]

Y. Ren, J. He, X. Tan, T. Qin, Z. Zhao, and T.-Y. Liu, “PopMAG: Pop
Music Accompaniment Generation,” ACM International Conference on
Multimedia (MM), 2020.



      
[8]

Z. Guo, J. Kang, and D. Herremans, “A Domain-Knowledge-Inspired Music
Embedding Space and a Novel Attention Mechanism for Symbolic Music
Modeling,” AAAI Conference on Artificial Intelligence (AAAI), 2023.



      
[9]

J. Liu, Y. Dong, Z. Cheng, X. Zhang, X. Li, F. Yu, and M. Sun, “Symphony
Generation with Permutation Invariant Language Model,” Conference of
the International Society for Music Information Retrieval (ISMIR), 2022.



      
[10]

Y. Tay, M. Dehghani, D. Bahri, and D. Metzler, “Efficient transformers: A
survey,” ACM Computing Surveys, vol. 55, no. 6, 2022.



      
[11]

Y.-H. H. Tsai, S. Bai, M. Yamada, L.-P. Morency, and R. Salakhutdinov,
“Transformer Dissection: An Unified Understanding for
Transformer’s Attention via the Lens of Kernel,” Empirical
Methods in Natural Language Processing (EMNLP), 2019.



      
[12]

M. Agarwal, C. Wang, and G. Richard, “F-stripe: Fast structure-informed
positional encoding for symbolic music generation,” International
Conference on Acoustics, Speech and Signal Processing (ICASSP), 2025.



      
[13]

A. Liutkus, O. Cífka, S.-L. Wu, U. Simsekli, Y.-H. Yang, and G. Richard,
“Relative Positional Encoding for Transformers with Linear
Complexity,” International Conference on Machine Learning (ICML),
2021.



      
[14]

A. Rahimi and B. Recht, “Random features for large-scale kernel machines,”
Annual Conference on Neural Information Processing Systems (NeurIPS),
2007.



      
[15]

J. Su, M. Ahmed, Y. Lu, S. Pan, W. Bo, and Y. Liu, “Roformer: Enhanced
transformer with rotary position embedding,” Neurocomputing, vol.
568, p. 127063, 2024.



      
[16]

G. Ke, D. He, and T. Liu, “Rethinking positional encoding in language
pre-training,” International Conference on Learning Representations
(ICLR), 2021.



      
[17]

T. Chang, Y. Xu, W. Xu, and Z. Tu, “Convolutions and self-attention:
Re-interpreting relative positions in pre-trained language models,”
Annual Meeting of the Association for Computational Linguistics (ACL),
2021.



      
[18]

P.-C. Chen, H. Tsai, S. Bhojanapalli, H. W. Chung, Y.-W. Chang, and C.-S.
Ferng, “A simple and effective positional encoding for transformers,”
Empirical Methods in Natural Language Processing (EMNLP), 2021.



      
[19]

A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez,
L. Kaiser, and I. Polosukhin, “Attention Is All You Need,”
Annual Conference on Neural Information Processing Systems (NeurIPS),
2017.



      
[20]

K. M. Choromanski, V. Likhosherstov, D. Dohan, X. Song, A. Gane, T. Sarlos,
P. Hawkins, J. Q. Davis, A. Mohiuddin, L. Kaiser, D. B. Belanger, L. J.
Colwell, and A. Weller, “Rethinking Attention with Performers,”
International Conference on Machine Learning (ICML), 2021.



      
[21]

A. Katharopoulos, A. Vyas, N. Pappas, and F. Fleuret, “Transformers are
RNNs: Fast Autoregressive Transformers with Linear Attention,”
International Conference on Machine Learning (ICML), 2020.



      
[22]

S. Zhuoran, Z. Mingyuan, Z. Haiyu, Y. Shuai, and L. Hongsheng, “Efficient
Attention: Attention with Linear Complexities,” IEEE Winter
Conference on Applications of Computer Vision (WACV), 2021.



      
[23]

P. Shaw, J. Uszkoreit, and A. Vaswani, “Self-attention with relative position
representations,” Annual Conference of the North American Chapter of
the Association for Computational Linguistics (NAACL), 2018.



      
[24]

S. Black, S. Biderman, E. Hallahan, Q. Anthony, L. Gao, L. Golding, H. He,
C. Leahy, K. McDonell, J. Phang, M. Pieler, U. S. Prashanth, S. Purohit,
L. Reynolds, J. Tow, B. Wang, and S. Weinbach, “GPT-NeoX-20B: An
open-source autoregressive language model,” Annual Meeting of the
Association for Computational Linguistics (ACL), 2022.



      
[25]

G. Team, T. Mesnard, C. Hardin, R. Dadashi, S. Bhupatiraju, S. Pathak,
L. Sifre, M. Rivière, M. S. Kale, J. Love, P. Tafti, L. Hussenot, P. G.
Sessa, A. Chowdhery, A. Roberts, A. Barua, A. Botev, A. Castro-Ros, A. Slone,
A. Héliou, A. Tacchetti, A. Bulanova, A. Paterson, B. Tsai, B. Shahriari,
C. L. Lan, C. A. Choquette-Choo, C. Crepy, D. Cer, D. Ippolito, D. Reid,
E. Buchatskaya, E. Ni, E. Noland, G. Yan, G. Tucker, G.-C. Muraru,
G. Rozhdestvenskiy, H. Michalewski, I. Tenney, I. Grishchenko, J. Austin,
J. Keeling, J. Labanowski, J.-B. Lespiau, J. Stanway, J. Brennan, J. Chen,
J. Ferret, J. Chiu, J. Mao-Jones, K. Lee, K. Yu, K. Millican, L. L. Sjoesund,
L. Lee, L. Dixon, M. Reid, M. Mikuła, M. Wirth, M. Sharman, N. Chinaev,
N. Thain, O. Bachem, O. Chang, O. Wahltinez, P. Bailey, P. Michel, P. Yotov,
R. Chaabouni, R. Comanescu, R. Jana, R. Anil, R. McIlroy, R. Liu, R. Mullins,
S. L. Smith, S. Borgeaud, S. Girgin, S. Douglas, S. Pandya, S. Shakeri,
S. De, T. Klimenko, T. Hennigan, V. Feinberg, W. Stokowiec, Y. hui Chen,
Z. Ahmed, Z. Gong, T. Warkentin, L. Peran, M. Giang, C. Farabet, O. Vinyals,
J. Dean, K. Kavukcuoglu, D. Hassabis, Z. Ghahramani, D. Eck, J. Barral,
F. Pereira, E. Collins, A. Joulin, N. Fiedel, E. Senter, A. Andreev, and
K. Kenealy, “Gemma: Open models based on gemini research and technology,”
2024. [Online]. Available: https://arxiv.org/abs/2403.08295



      
[26]

H. Touvron, T. Lavril, G. Izacard, X. Martinet, M.-A. Lachaux, T. Lacroix,
B. Rozière, N. Goyal, E. Hambro, F. Azhar, A. Rodriguez, A. Joulin,
E. Grave, and G. Lample, “Llama: Open and efficient foundation language
models,” 2023. [Online]. Available: https://arxiv.org/abs/2302.13971



      
[27]

A. Chowdhery, S. Narang, J. Devlin, M. Bosma, G. Mishra, A. Roberts, P. Barham,
H. W. Chung, C. Sutton, S. Gehrmann, P. Schuh, K. Shi, S. Tsvyashchenko,
J. Maynez, A. Rao, P. Barnes, Y. Tay, N. Shazeer, V. Prabhakaran, E. Reif,
N. Du, B. Hutchinson, R. Pope, J. Bradbury, J. Austin, M. Isard, G. Gur-Ari,
P. Yin, T. Duke, A. Levskaya, S. Ghemawat, S. Dev, H. Michalewski, X. Garcia,
V. Misra, K. Robinson, L. Fedus, D. Zhou, D. Ippolito, D. Luan, H. Lim,
B. Zoph, A. Spiridonov, R. Sepassi, D. Dohan, S. Agrawal, M. Omernick, A. M.
Dai, T. S. Pillai, M. Pellat, A. Lewkowycz, E. Moreira, R. Child, O. Polozov,
K. Lee, Z. Zhou, X. Wang, B. Saeta, M. Diaz, O. Firat, M. Catasta, J. Wei,
K. Meier-Hellstern, D. Eck, J. Dean, S. Petrov, and N. Fiedel, “Palm:
scaling language modeling with pathways,” J. Mach. Learn. Res.,
vol. 24, no. 1, Jan. 2023.



      
[28]

kaikondev, “Things i’m learning while training superhot,” 2023. [Online].
Available: https://kaiokendev.github.io/til



      
[29]

S. Chen, S. Wong, L. Chen, and Y. Tian, “Extending co
  - rev_ev_12047af02150f2d44d354080 · wrk_1135cc6a4dd139fa2320d4e3 · parsed_72fe06d4911518dc63a1432d [72000, 75617): ntext window of large
language models via positional interpolation,” arXiv, 2023. [Online].
Available: https://arxiv.org/abs/2306.15595



      
[30]

S. Wang, I. Kobyzev, P. Lu, M. Rezagholizadeh, and B. Liu, “Resonance rope:
Improving context length generalization of large language models,”
Annual Meeting of the Association for Computational Linguistics (ACL),
2024.



      
[31]

S. Pawar, S. M. T. I. Tonmoy, S. M. M. Zaman, V. Jain, A. Chadha, and A. Das,
“The what, why, and how of context length extension techniques in large
language models – a detailed survey,” arXiv, 2024. [Online].
Available: https://arxiv.org/abs/2401.07872



      
[32]

F. Barbero, A. Vitvitskyi, C. Perivolaropoulos, R. Pascanu, and
P. Veličković, “Round and round we go! what makes rotary positional
encodings useful?” International Conference on Learning
Representations (ICLR), 2025.



      
[33]

B. Scholkopf and A. J. Smola, Learning with Kernels: Support Vector
Machines, Regularization, Optimization, and Beyond. MIT Press, 2001.



      
[34]

A. Rahimi and B. Recht, “Weighted sums of random kitchen sinks: replacing
minimization with randomization in learning,” Annual Conference on
Neural Information Processing Systems (NeurIPS), 2008.



      
[35]

Z. Qin, W. Sun, K. Lu, H. Deng, D. Li, X. Han, Y. Dai, L. Kong, and Y. Zhong,
“Linearized relative positional encoding,” Transactions on Machine
Learning Research, 2023.



      
[36]

Z. Wang, K. Chen, J. Jiang, Y. Zhang, M. Xu, S. Dai, X. Gu, and G. Xia,
“POP909: A Pop-song Dataset for Music Arrangement
Generation,” Conference of the International Society for Music
Information Retrieval (ISMIR), 2020.



      
[37]

S. Dai, H. Zhang, and R. B. Dannenberg, “Automatic Analysis and Influence
of Hierarchical Structure on Melody, Rhythm and Harmony in
Popular Music,” Joint Conference on AI Music Creativity (AIMC),
2020.



      
[38]

Y. Bengio, J. Louradour, R. Collobert, and J. Weston, “Curriculum
learning,” International Conference on Machine Learning (ICML),
2009.



      
[39]

J.-C. Wang, J. B. L. Smith, W.-T. Lu, and X. Song, “Supervised metric learning
for music structure features,” Conference of the International Society
for Music Information Retrieval (ISMIR), 2021.



      
[40]

S.-L. Wu and Y.-H. Yang, “Musemorphose: Full-song and fine-grained piano music
style transfer with one transformer vae,” IEEE/ACM Transactions on
Audio, Speech, & Language Processing (TASLP), vol. 31, pp. 1953–1967,
2023.



      
[41]

B. Haki, M. Nieto, T. Pelinski, and S. Jordà Puig, “Real-time drum
accompaniment using transformer architecture,” Joint
Conference on AI Music Creativity (AIMC), 2022.



      
[42]

D. S. Moore and S. Kirkland, The Basic Practice of Statistics,
2nd ed. W. H. Freeman & Co., 1999.



      
[43]

H. Levene, “Robust tests for equality of variances,” Contributions to
probability and statistics. Essays in honor of Harold Hotelling, pp.
279–292, 1961.



      
[44]

B. L. Welch, “The generalization of ‘student’s’ problem when several different
population variances are involved,” Biometrika, vol. 34, no. 1/2, pp.
28–35, 1947.



      
[45]

A. Favero, A. Sclocchi, F. Cagnetta, P. Frossard, and M. Wyart, “How
compositional generalization and creativity improve as diffusion models are
trained,” arXiv, 2025. [Online]. Available:
https://arxiv.org/abs/2502.12089



      
[46]

K. Mei, H. Talebi, M. Ardakani, V. M. Patel, P. Milanfar, and M. Delbracio,
“The power of context: How multimodality improves image super-resolution,”
arXiv, 2025. [Online]. Available:
https://arxiv.org/abs/2503.14503



    




  - rev_ev_1c89862d3ad9fa08d4140041 · wrk_8387836f5bcb5760dc0f80fb · parsed_7ebd1a4dd388f1d6c110192c [0, 8000): 
F-StrIPE: Fast Structure-Informed Positional Encoding for Symbolic Music Generation


Thanks: This work was funded by the European Union (ERC, HI-Audio, 101052978). Views and opinions expressed are however those of the author(s) only and do not necessarily reflect those of the European Union or the European Research Council. Neither the European Union nor the granting authority can be held responsible for them. The accompanying website at bit.ly/faststructurepe contains music samples and code.



Manvi Agarwal,
Changhong Wang,
Gaël Richard

Affiliation: LTCI, Télécom Paris, Institut Polytechnique de Paris, France



Abstract

    
While music remains a challenging domain for generative models like Transformers, recent progress has been made by exploiting suitable musically-informed priors. One technique to leverage information about musical structure in Transformers is inserting such knowledge into the positional encoding (PE) module. However, Transformers carry a quadratic cost in sequence length. In this paper, we propose F-StrIPE, a structure-informed PE scheme that works in linear complexity. Using existing kernel approximation techniques based on random features, we show that F-StrIPE is a generalization of Stochastic Positional Encoding (SPE). We illustrate the empirical merits of F-StrIPE using melody harmonization for symbolic music.

  



Index Terms: 
music generation, symbolic music, transformers, positional encoding, kernels.




I Introduction



Owing to their remarkable ability to produce realistic, high-quality samples, deep generative models are attracting significant interest. Two interdependent factors have been clearly established as being important for their superior performance: voluminous data and ever-increasing parameter counts [1]. Domains with abundant data – text, vision and speech – have successfully exploited these factors. In comparison, the limited size of publicly-available music datasets places an implicit limit on the size of the models that can be used, making music a challenging data domain.




The introduction of Transformers and attention has accelerated the advances in deep generative models and music has been no stranger to this phenomenon. However, generated music often lacks long-term coherence and organization, which are hallmarks of real music [2].
One way of improving music generation is to embed prior knowledge about musical structure into data-driven models [3, 4, 5], for example, through the positional encoding (PE) module of Transformers [6, 7, 8, 9].
This is an attractive option that provides a drop-in replacement for vanilla, structure-free PE without added complexity or training pipeline changes.




Despite their successes, Transformers bear a quadratic complexity in sequence length, which restricts their use on long sequences. Kernel approximations can be used to mitigate this cost [10, 11].




In this work, we unite these two strands of research, one of which aims to improve Transformers for music generation by using informative priors, and the other that employs kernel approximations to achieve low-complexity Transformers that are able to process long sequences.
In particular, we propose F-StrIPE, a fast structure-informed positional encoding method that works in linear complexity. We show that F-StrIPE is a generalization of Stochastic Positional Encoding (SPE) [12], an existing structure-free positional encoding technique, as sketched in Figure 1. We do this by using Random Fourier Features [13], thereby drawing on and providing a connection to previous work on kernel approximation for efficient attention. We empirically evaluate F-StrIPE on the symbolic music generation task of melody harmonization and show that, compared to the features used by SPE, Random Fourier Features are better-suited to structure-informed PE. We demonstrate how structure can be efficiently used in Transformers for music generation, giving us the coveted twin benefits of better performance and lower computational cost.



 Refer to caption 
Fig. 1: A schematic showing our main contributions (best viewed in colour).

 Refer to caption 
Fig. 2: A visual representation of the connection between Stochastic Positional Encoding and Random Fourier Features (best viewed in colour). The variables referenced here are detailed in Sections II and III.




II Background



II-A Transformers and Positional Encoding



The Transformer [14] is a sequence-to-sequence architecture that processes all timesteps in a sequence parallely using attention. Given input sequence  [\mathbf{x}_{1},...,\mathbf{x}_{T}] , each element of the output sequence is:




	
 \mathbf{y}_{m}=\frac{\sum_{n}\mathsf{a}_{mn}\mathbf{v}_{n}}{\sum_{n}\mathsf{a}_{mn}}\text{ with }\mathsf{a}_{mn}=\text{exp}\bigg(\frac{a_{mn}}{\sqrt{D}}\bigg) 	
	
(1)	





where  a_{mn}=\mathbf{q}_{m}\mathbf{k}_{n}^{\top}  is the attention coefficient or “similarity score” for a pair of timesteps  (m,n) , with  m,n\in\{1,...,T\} .
The query, key and value vectors  \mathbf{q}_{m},\mathbf{k}_{m},\mathbf{v}_{m}  are obtained by linearly transforming input  \mathbf{x}_{m} . Since attention executes pairwise computation among all timesteps, Transformers are invariant to permutations in the temporal order of inputs. Hence, positional encoding (PE) is applied to provide the model with a sense of time. Positional information can be incorporated in two places: at the input or during attention computation. The latter is called Relative Positional Encoding (RPE) and we focus on this approach here.






II-B Efficient Attention with Positional Information



Attention has quadratic complexity in sequence length. To address this, a kernelized form of attention was introduced:




	
 \mathsf{a}_{mn}=\mathcal{K}(\mathbf{q}_{m},\mathbf{k}_{n})=\mathbb{E}\Big[\phi(\mathbf{q}_{m})\phi(\mathbf{k}_{n})^{\top}\Big] 	
	
(2)	





where  \mathcal{K}  is a positive (semi)definite kernel and  \phi(\mathbf{x}):\mathbb{R}^{D}\to\mathbb{R}^{D_{\phi}}  defines a randomized feature map for  \mathbf{x}  [11, 15]. With multiple instantiations,  \phi  captures, on average, the relationship between  \mathbf{q}_{m}  and  \mathbf{k}_{n} , typified by  \mathcal{K} . Thus, coefficients  \mathsf{a}_{mn}  need not be computed explicitly, which produces linear-complexity Transformers.




The efficient formulation described above is not directly applicable to RPE which, as introduced in [16], requires the explicit computation of attention coefficients  a_{mn} . This gap was addressed by Stochastic Positional Encoding [12], which approximates attention as:







	
 a_{mn}\approx\left[\sum_{d=1}^{D}\hbox to0.0pt{$\displaystyle\overbrace{\phantom{\text{diag}(\mathbf{Q}_{:,d})\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}}{\sqrt{R}}}}^{\mathbf{Q}^{\text{SFF}}}$\hss}\text{diag}(\mathbf{Q}_{:,d})\underbrace{\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}}{\sqrt{R}}\hbox to0.0pt{$\displaystyle\overbrace{\phantom{\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}{}^{\top}}{\sqrt{R}}\text{diag}(\mathbf{K}^{\top}_{:,d})}}^{\mathbf{K}^{\text{SFF}}}$\hss}\frac{\mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}{}^{\top}}{\sqrt{R}}}_{\approx\mathbf{P}_{d}}\text{diag}(\mathbf{K}^{\top}_{:,d})\right]_{mn} 	
	
(3)	





In SPE, content information ( \mathbf{Q} / \mathbf{K} ) is combined with context information ( \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d} / \mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d} ) in the matrices  \mathbf{Q}^{\text{SFF}}  and  \mathbf{K}^{\text{SFF}} . Note that, for the sake of brevity, we use the convention ‘ \mathbf{Q} / \mathbf{K} ’ as a shorthand to mean ‘ \mathbf{Q}  (respectively  \mathbf{K} )’ in this paper. SPE uses the feature maps  \phi  proposed in earlier work [17, 18], but applies them to  \mathbf{Q}^{\text{SFF}}  and  \mathbf{K}^{\text{SFF}}  (3) instead of  \mathbf{Q}  and  \mathbf{K}  (2).
In (3),  \mathbf{Q}_{:,d}/\mathbf{K}_{:,d}  extracts a  T_{Q}/T_{K} -dimensional vector containing the 
  - rev_ev_285e3033b37e8dec9a5853be · wrk_8387836f5bcb5760dc0f80fb · parsed_7ebd1a4dd388f1d6c110192c [8000, 16000):  d^{th}  dimension for all timesteps of the query/key matrix. The positional matrix  \mathbf{P}_{d}  captures the relationship between all pairs  (m,n)  of timesteps that come from the positional index sequences  \mathcal{P}_{Q}=\{1,...,m,...,T_{Q}\}  and  \mathcal{P}_{K}=\{1,...,n,...,T_{K}\} .  \mathbf{P}_{d}  is approximated by using  R  feature realizations of  \mathcal{P}_{Q}  and  \mathcal{P}_{K} . These realizations are collected in the positional representation matrices  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}  and  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d} , which are given as:




	
 \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q/K}_{d}=\frac{\boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right)\text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)\mathbf{Z}_{d}}{\sqrt{2N_{f}}} 	
	
(4)	


The first term,  \boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right) , represents sinusoidal features for the index sequence  \mathcal{P}_{Q/K} . These features are parameterized by  N_{f}  frequencies, collected in  \boldsymbol{f}_{d} , and their phase shifts, collected in  \boldsymbol{\theta}_{d} . The second term,  \text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right) , consists of gains that apply to the sinusoidal features. Finally, the last term,  \mathbf{Z}_{d} , consists of i.i.d. entries from a zero-mean, unit-variance Gaussian distribution. The sinusoidal features are given by:







	
 [\boldsymbol{\Omega}(\mathcal{P},\boldsymbol{f},\boldsymbol{\theta})]_{ij}=\begin{cases}\cos\left(2\pi\mathbf{f}[\omega]p_{i}+\boldsymbol{\theta}[\omega]\right)&\text{ if }j=2\omega\\
\sin\left(2\pi\mathbf{f}[\omega]p_{i}+\boldsymbol{\theta}[\omega]\right)&\text{ else }\end{cases} 	
	
(5)	





where  i  runs over timesteps, such that  p_{i}  is the  i^{\text{th}}  timestep of index sequence  \mathcal{P}  and  \omega  runs over frequencies. The variable  j  allows us to apply the same frequency  \mathbf{f}[\omega]  to a pair of cosine and sine features.




We call this feature representation technique, which uses (4) and (5), Stochastic Fourier Features (SFF). We visualize the different components of SFF in the first row of Figure 2. In particular, we illustrate the features  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q}_{d}  and  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{K}_{d}  when all gains are 1 and all phase shifts are 0.








III Methods



III-A Structure-informed positional encoding



As we hinted in Section II, positional encoding depends on a sequence  \mathcal{P}=[p_{1},p_{2},...,p_{T}]  of positional indices. In standard PE, which does not utilize structure,  p_{i}=i , which makes  \mathcal{P}  a linear grid. When structure is included in PE,  p_{i}=s_{\ell}(i) , where  s_{\ell}(i)  gives the structural label at level  \ell  (e.g. chord) for timestep  i . In this case,  s_{\ell}(i)=s_{\ell}(i^{\prime})  is possible for  i\neq i^{\prime} , making  \mathcal{P}  a non-linear grid. In fact, we can consider vectorial positional indices with multiple resolutions of structural organization. Consequently, we obtain  p_{i}=\mathbf{s}(i) , where  \mathbf{s}(i)=[s_{1}(i),...,s_{\ell}(i),...,s_{L}(i)]  is a vector of  L  structural labels. Viewed in this way, PEs with structure can simply be used as a drop-in replacement for PEs without structure by replacing the form of  p_{i} , giving us richer positional information. This is a way to flexibly represent domain-specific prior knowledge about the underlying data domain.






III-B Adding structure to SPE: F-StrIPE:SFF



In order to use rich positional information in SPE, we can augment the sinusoidal feature matrix  \boldsymbol{\Omega}  from (5) to be:




	
 [\boldsymbol{\Omega}(\mathcal{P},\boldsymbol{f},\boldsymbol{\theta})]_{ij}=\begin{cases}\cos\left(2\pi\mathbf{f}[\omega,:]^{\top}p_{i}+\boldsymbol{\theta}[\omega]\right)&\text{ if }j=2\omega\\
\sin\left(2\pi\mathbf{f}[\omega,:]^{\top}p_{i}+\boldsymbol{\theta}[\omega]\right)&\text{ else }\end{cases} 	
	
(6)	


Here, we use the vectorial formulation of structure-aware positional indices  p_{i}=\mathbf{s}(i) , unlike (5) where  p_{i}=i  was a sequence of structure-free positional indices linked solely to the passage of time. Whereas in (5),  \mathbf{f}[\omega]  was a single frequency,  \mathbf{f}[\omega,:]  in (6) is a vector of frequencies. Therefore, each frequency  \mathbf{f}[\omega,\ell]  in this vector acts on the  \ell^{\text{th}}  structural label at timestep  i . We can combine (3), (4) and (6) to obtain a fast structure-aware PE technique that uses Stochastic Fourier Features. We call this method F-StrIPE:SFF.






III-C Asymptotic case of SFF: Random Fourier Features



Using Equations (3) and (4), we can express the SFF approximation of the positional matrix  \mathbf{P}_{d}  for arbitrary timesteps  m  and  n  as:




	
 \mathbf{P}_{d}[m,n]\approx\Big[\Omega_{\mathcal{Q}}^{d}[m,:](\mathbf{Z}_{d}\mathbf{Z}_{d}^{\top})\Omega_{\mathcal{K}}^{d^{\top}}[:,n]\Big]/R\\
 	
	
(7)	





where we use the abbreviation  \Omega_{\mathcal{A}}^{d}=\boldsymbol{\Omega}\left(\mathcal{P}_{A},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{A}\right)\text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right) . We observe that  \mathbf{Z}_{d}\mathbf{Z}_{d}^{\top}=\widehat{\mathbf{C}}_{d}  acts as an empirical covariance matrix for the features  \Omega_{\mathcal{Q}}^{d}  and  \Omega_{\mathcal{K}}^{d} . Since  \mathbf{Z}_{d}  has zero mean and unit variance, as  R\to\infty ,  \widehat{\mathbf{C}}_{d}  approaches the theoretical covariance matrix  \mathbf{C}_{d}=\mathbf{I}_{2N_{f}} .
In the ideal case of  \mathbf{C}_{d} , (7) simplifies to  \mathbf{P}_{d}[m,n]\approx\Omega_{\mathcal{Q}}^{d}[m,:]\Omega_{\mathcal{K}}^{d^{\top}}[:,n] , giving:




	
 \mathbf{P}_{d}[m,n]\approx\frac{1}{N_{f}}\sum_{\omega=1}^{N_{f}}\Lambda_{\omega}\cos\Big(f_{\omega}(\mathcal{P}_{Q}[m]-\mathcal{P}_{K}[n])+\Theta_{\omega}\Big) 	
	
(8)	


where  \Lambda_{\omega}  is the gain contributed by the matrices  \text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)  and  \Theta_{\omega}  is the phase-shift contributed by  \boldsymbol{\theta}^{Q}_{d}  and  \boldsymbol{\theta}^{K}_{d} . This representation has been studied in previous work, where it is called Random Fourier Features (RFF) [13, 19].






III-D Generalizing F-StrIPE:SFF to F-StrIPE



Using this insight, we can redesign the positional feature matrices from (4) to be:




	
 \mathbf{P}^{Q/K}_{d}=\boldsymbol{\Omega}\left(\mathcal{P}_{Q/K},\boldsymbol{f}_{d},\boldsymbol{\theta}_{d}^{Q/K}\right)\text{diag}\left(\ddot{\boldsymbol{\lambda}_{d}}\right)/\sqrt{N_{f}} 	
	
(9)	


where the sinusoidal features  \boldsymbol{\Omega}  uses structure-aware positional indices as given in (6). With this, we can now modify (3) to use  \mathbf{P}^{Q/K}_{d}  in place of  \mathbf{\tilde{\text{$\mathbf{P}$}}}^{Q/K}_{d} , giving us  \mathbf{Q}^{\text{RFF}}/\mathbf{K}^{\text{RFF}}  in place of  \mathbf{Q}^{\text{SFF}}/\mathbf{K}^{\text{SFF}} . To signify that such a PE technique generalizes F-StrIPE:SFF to use RFF in place of SFF, we call this method F-StrIPE.




In the second row of Figure 2, similar to SFF, we show the different components of RFF in the case where gains are 1 and phase shifts are 0. RFF can be understood as the ideal case of SFF where  R\to\infty . Seen in this way, RFF gives us a noiseless estimate of  \mathbf{P}_{d}  with direct access to the theoretical covariance matrix  \mathbf{C}_{d} .








IV Experiments



We assess the merits of our approaches on the task of melody harmonization for symbolic music.




IV-A Dataset and Input Representation



We use the Chinese POP909 dataset [20] and three levels of structural labels with different resolutions [21]: melodic pitch ( 16^{th} -note), chord (quarter-note) and phrase (measure). Each MIDI file in this dataset consists of three tracks: melody, bridge (second melody) and piano (accompaniment).
We use the 
  - rev_ev_32438e023425f5838f34ad99 · wrk_8387836f5bcb5760dc0f80fb · parsed_7ebd1a4dd388f1d6c110192c [16000, 24000): POP909 alignment dataset [6] to correctly match the structural labels with the input. We convert the MIDI files to binary pianorolls  \mathbf{X}\in\mathbb{B}^{(n_{\text{tracks}}\times 128)\times n_{\text{time}}},\mathbb{B}=\{0,1\} , where  n_{\text{tracks}}  is the number of tracks and  n_{\text{time}}  is the number of timesteps in the pianoroll.






IV-B Task Setup



Given the sequence for the melody and bridge tracks  \big[\mathbf{x}_{n}\in\mathbb{B}^{(n_{\text{tracks}}-1)\times 128}\big]  as input, with  n\in\{1,...,n_{\text{time}}\} , the model must predict all tracks  \big[\mathbf{y}_{n}\in\mathbb{B}^{n_{\text{tracks}}\times 128}\big] . We expect the model to produce the complete accompaniment track for all timesteps at once, without conditioning later predictions on earlier predictions.
We use two settings: (16, 16) and (16, 64). The first number is the sequence length (in measures) for training and the second is that used for testing.






IV-C Model and Training



We use a 2-layer causal encoder Transformer with 4 heads and 512 model dimension. Training for 15 epochs with a batch size of 8, we use gradient clipping and curriculum learning [22]. We use two learning rate schedulers: a linear warmup and an epoch-wise decay.
We do a grid-search for two hyperparameters: learning rate (choices:  \{1,5,10\}\times 0.0001 ) and post-processing binarization strategy [6] (choices: thresholding, thresholding with merge). While the first binarization strategy uses a fixed threshold, the second additionally fills the gap between notes if the gap is less than a minimum distance.






IV-D Baselines and Our Methods



We consider three types of baselines: (i) Transformers without PE (NoPE [11, 23]), (ii) Transformers with efficient, approximate atttention but no structural information in PE (SPE [12]), and (iii) Transformers with structural information in PE but using inefficient, exact attention (S S-RPE [6]).
From our methods, we use F-StrIPE with the three structural levels described in Section IV-A. We also assess the influence of different random features with F-StrIPE:SFF using all structural levels.
We perform ablations on F-StrIPE by selecting one level at a time during training. Finally, we use the best-performing structural level from the F-StrIPE ablations to additionally do an ablation study with F-StrIPE:SFF.






IV-E Evaluation



We choose a collection of musically-motivated metrics from the literature, guided by four criteria.




To assess large- and small-scale structural properties, we use Self-Similarity Matrix Distance (SSMD) [24]. For both the target and the prediction, we calculate chroma vectors, giving us the number of onset occurrences per chroma in every half-measure. We then compose a self-similarity matrix (SSM) for each chroma vector by taking the pairwise cosine similarities between all elements of the vector. The SSMD is the mean absolute difference between the SSM of the target and the SSM of the prediction.




For melodic consistency, we use Chroma Similarity (CS) [24]. Using the aforementioned method of constructing chroma vectors, we compute the CS as the mean cosine similarity between corresponding entries of the target chroma vector and the prediction chroma vector.




For rhythmic consistency, we use Grooving pattern Similarity (GS) [2]. The grooving pattern of a piece of music is a vector that encodes a 1 for the quarter-notes where onsets occur and 0 for those where no onsets occur. After obtaining the grooving patterns of the target and prediction, we compute the GS as the percentage of quarter-notes where the corresponding pattern values match.




To gauge polyphonicity, we use Note Density Distance (NDD) [6, 25]. We calculate the total number of pitches in each  16^{\text{th}} -note of the target and prediction. The NDD is the average percentage of missing pitches in the prediction, with the number of pitches in the target giving us the maximum possible value.








Method	
Train = 16 bars; Test = 16 bars	
Train = 16 bars; Test = 64 bars	


CS	
SSMD	
GS	
NDD	
CS	
SSMD	
GS	
NDD	


 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	
 \uparrow 	
 \downarrow 	




NoPE	
02.68  \pm  0.2	
29.31  \pm  0.0*	
07.82  \pm  0.1	
93.94  \pm  0.0*	
02.67  \pm  0.2	
27.60  \pm  0.0*	
07.80  \pm  0.2	
92.49  \pm  0.1	


S S-RPE	
14.52  \pm  0.7	
28.92  \pm  0.1	
21.58  \pm  0.9	
88.48  \pm  0.5	
 \diagdown 	
 \diagdown 	
 \diagdown 	
 \diagdown 	


SPE [12]	
01.07  \pm  0.0*	
29.33  \pm  0.0*	
06.02  \pm  0.0*	
94.65  \pm  0.0*	
06.71  \pm  0.3	
27.59  \pm  0.0*	
12.62  \pm  0.3	
91.48  \pm  0.1	


F-StrIPE	
11.84  \pm  1.2	
29.18  \pm  0.0*	
18.62  \pm  1.4	
90.93  \pm  0.6	
09.13  \pm  1.2	
27.53  \pm  0.0*	
14.70  \pm  1.7	
90.30  \pm  0.3	


F-StrIPE:M	
001.9  \pm  0.1	
29.31  \pm  0.0*	
07.07  \pm  0.1	
94.27  \pm  0.0*	
02.22  \pm  0.1	
27.60  \pm  0.0*	
07.42  \pm  0.2	
92.69  \pm  0.0*	


F-StrIPE:C	
16.61  \pm  1.5*	
28.71  \pm  0.1*	
23.19  \pm  2.7*	
86.42  \pm  0.4*	
13.29  \pm  1.1	
27.15  \pm  0.1*	
16.73  \pm  0.9	
85.61  \pm  0.4*	


F-StrIPE:P	
02.07  \pm  0.1	
29.31  \pm  0.0*	
07.23  \pm  0.1	
94.20  \pm  0.0*	
02.31  \pm  0.1	
27.60  \pm  0.0*	
07.56  \pm  0.1	
92.62  \pm  0.0*	


F-StrIPE:SFF	
02.75  \pm  3.0	
29.32  \pm  0.0*	
08.15  \pm  3.5	
94.18  \pm  0.9	
06.49  \pm  0.3	
27.58  \pm  0.0*	
12.09  \pm  0.7	
91.46  \pm  0.1	


F-StrIPE:SFF:C	
04.72  \pm  3.9	
29.25  \pm  0.1	
10.22  \pm  4.6	
93.11  \pm  1.5	
10.35  \pm  1.0	
27.44  \pm  0.1	
12.09  \pm  0.7	
89.32  \pm  0.6	





TABLE I: Performance on melody harmonization. F-StrIPE:(M/C/P) are the ablations on F-StrIPE, described in Section IV-D, that apply RFF on only one structural level at a time - melodic pitch/chord/phrase. F-StrIPE:SFF:C applies SFF on chords, which is the best performing ablation setting with RFF. ‘0.0*’ refers to standard deviations that are lower than 0.05. ‘ \diagdown ’ refers to simulations where the given inference setting could not be accessed due to the heavy computational demands of the method.






V Results and Discussion







Method	
Additional Parameters	
Runtime Space Complexity	




S S-RPE [6]	
 \mathcal{O}(\mathcal{s}(\mathcal{h}\mathcal{d})^{2}+\ell(\mathcal{h}\mathcal{d})^{2}) 	
 \mathcal{O}(\ell\mathcal{t}^{2}\mathcal{h}\mathcal{d}) 	


SPE [12]	
 \mathcal{O}(\mathcal{h}\mathcal{d}N_{f}) 	
 \mathcal{O}(\ell\mathcal{t}\mathcal{h}\mathcal{d}N_{f}) 	


F-StrIPE	
 \mathcal{O}(\mathcal{s}\mathcal{h}\mathcal{d}N_{f}) 	
 \mathcal{O}(\mathcal{s}\ell\mathcal{t}\mathcal{h}\mathcal{d}N_{f}) 	





TABLE II: Complexity analysis for different methods with  \ell  layers,  \mathcal{h}  heads,  \mathcal{d}  head dimension,  \mathcal{s}  structures, and  \mathcal{t}  sequence length. A typical order for size is  \mathcal{s}<(\mathcal{h},\ell)<<\mathcal{d}<<<\mathcal{t} , with  \mathcal{s}  contributing the least and  \mathcal{t}  contributing the most, assuming equal growth rate.


In Table I, we report the mean and standard deviation on 3 seeds for each metric.




V-A Utility of structural information in PE



When we compare PEs without structure (NoPE, SPE) against PEs with structure (S S-RPE, F-StrIPE), we observe that the latter perform better. This matches previous findings reported in the literature [6] which argued that using structure in PE boosts performance, particularly in underdetermined problems such as melody harmonization.






V-B Influence of different random features



F-StrIPE:SFF adds structural information to SPE and F-StrIPE improves on this by using RFF in place of SFF. F-StrIPE:SFF yields marginal improvements over the performance of SPE in the (16, 16) scenario, in particular, on CS. This lends some additional support to our previous observation that structural information used in PE is useful. However, F-StrIPE, which uses a noise-free estimate of the positional matrix  \mathbf{P}_{d} , gives us significant boosts over the performance of F-StrIPE:SFF and
  - rev_ev_fe9f21ecc3a1651b61fa34b4 · wrk_8387836f5bcb5760dc0f80fb · parsed_7ebd1a4dd388f1d6c110192c [24000, 32000): , by extension, that of SPE, on both (16, 16) and (16, 64). These improvements are particularly noticeable in CS, GS and NDD and are especially pronounced in the (16, 16) setting. This emphasizes that the correct approximation techniques can strongly enhance the effect of augmenting our models with prior knowledge.






V-C Ablations on F-StrIPE and F-StrIPE:SFF



As described in Section IV-D, we perform ablations on structural levels used during training, resulting in models that are specialized to use only melody (F-StrIPE:M), only chord (F-StrIPE:C) or only phrase (F-StrIPE:P) as structural information. When we compare these models against F-StrIPE, which uses all three structures, we see first that F-StrIPE:M and F-StrIPE:P do worse than F-StrIPE on all metrics and both task settings. In fact, their performance drops lower than even NoPE. In contrast, F-StrIPE:C brings a clear advantage over F-StrIPE, with significant improvements on all metrics and both task settings. This fits our intuition that the accompaniment in pop songs can be nicely characterized by chord progressions [26, 27]. Our results show that using only chord information is better than using all structures simultaneously. This shows that while task-specific structural information can boost performance, ill-founded and generic priors can prove counterproductive. Thus, how prior knowledge is selected and incorporated into a deep-learning model should be an important consideration while designing such systems.






V-D Comparing complexities



These results should be viewed in the context of the complexity analysis presented in Table II. Compared to S S-RPE, SPE and F-StrIPE have linear complexity in sequence length, which makes a sizeable dent in the requirement for computational resources. Moreover, scaling up from SPE to F-StrIPE only adds a factor of  \mathcal{s} , corresponding to the number of structures we use in PE, which grows the slowest compared to all other variables. In fact, since the ablations use only a single structure at a time  (\mathcal{s}=1) , the complexity of our best-performing method, F-StrIPE:C, matches that of SPE.




Thus, on the one hand, in the worst case where multiple structures are needed, it only costs a small amount of additional computational resources. On the other hand, if we already know which structure is best-suited to our task, we can benefit from F-StrIPE and leverage prior knowledge in our model without needing any extra resources.






V-E Length Generalization



Finally, we see that models that are trained on 16 bars of music but tested on 64 bars of music reflect the same trends as seen in the models that were tested on 16 bars of music: structural information combined with RFF provides a sizeable improvement over baselines that either do not use structure or use structure but with SFF.




On CS and GS, the PEs that use SFF (SPE, F-StrIPE:SFF and F-StrIPE:SFF:C) show large improvements on the (16, 64) setting compared to the (16, 16) setting. This does not hold true for the RFF-based PEs, where some methods show small improvements and others show small deteriorations. Nevertheless, F-StrIPE:C outperforms all other PEs in the (16, 64) situation. This suggests that an in-depth comparative investigation of the characteristics of different approximation techniques is needed. Specifically, it would be interesting to understand which approximation is suited to what learning scenario and whether we can combine the strengths of different approximations to obtain a more robust, fast, structure-informed PE. Interestingly, in two metrics - SSMD and NDD - all the methods in Table I do marginally better in the (16, 64) scenario compared to the (16, 16) one.




The transfer of performance from the (16, 16) setting to the (16, 64) setting can be partly attributed to the presence of stereotypical structure and a high degree of repetition in pop songs [28, 29]. Thus, 16 measures of music could potentially contain much of the necessary information to generate much longer sequences. It would be interesting to quantatively assess whether this hypothesis is true.








VI Conclusion



In this paper, we demonstrated how structural information can be used in linear-complexity positional encoding, thereby retaining superior performance without sacrificing efficiency. We did this by first extending SPE to accept multi-resolution, structure-aware positional indices, obtaining F-StrIPE:SFF. Then, we showed the connection between SPE [12] and Random Fourier Features [13] and developed a novel method, called F-StrIPE, framed as a structure-aware generalization of SPE. The combination of these two interventions — using structure and using Random Fourier Features — gave us a fast, structure-informed positional encoding method that outperformed SPE, F-StrIPE:SFF and other competitive baselines on melody harmonization for symbolic music.






References



      
[1]

J. Kaplan, S. McCandlish, T. Henighan, T. B. Brown, B. Chess, R. Child,
S. Gray, A. Radford, J. Wu, and D. Amodei, “Scaling laws for neural language
models,” 2020, preprint arXiv:2001.08361.



      
[2]

S. Wu and Y. Yang, “The Jazz Transformer on the Front Line:
Exploring the Shortcomings of AI-composed Music through
Quantitative Measures,” Conference of the International Society
for Music Information Retrieval (ISMIR), 2020.



      
[3]

S. Ji, X. Yang, and J. Luo, “A survey on deep learning for symbolic music
generation: Representations, algorithms, evaluations, and challenges,”
ACM Computing Surveys, vol. 56, no. 1, 2023.



      
[4]

G. Richard, V. Lostanlen, Y.-H. Yang, and M. Müller, “Model-based deep
learning for music information research: Leveraging diverse knowledge sources
to enhance explainability, controllability, and resource efficiency,”
IEEE Signal Processing Magazine, vol. 41, no. 6, pp. 51–59, 2024.



      
[5]

K. Bhandari and S. Colton, “Motifs, Phrases, and Beyond: The Modelling
of Structure in Symbolic Music Generation,” International
Conference on Computational Intelligence in Music, Sound, Art and Design,
2024.



      
[6]

M. Agarwal, C. Wang, and G. Richard, “Structure-Informed Positional
Encoding for Music Generation,” International Conference on
Acoustics, Speech and Signal Processing (ICASSP), 2024.



      
[7]

Y. Ren, J. He, X. Tan, T. Qin, Z. Zhao, and T.-Y. Liu, “PopMAG: Pop
Music Accompaniment Generation,” ACM International Conference on
Multimedia (MM), 2020.



      
[8]

Z. Guo, J. Kang, and D. Herremans, “A Domain-Knowledge-Inspired Music
Embedding Space and a Novel Attention Mechanism for Symbolic Music
Modeling,” AAAI Conference on Artificial Intelligence (AAAI), 2023.



      
[9]

J. Liu, Y. Dong, Z. Cheng, X. Zhang, X. Li, F. Yu, and M. Sun, “Symphony
Generation with Permutation Invariant Language Model,” Conference of
the International Society for Music Information Retrieval (ISMIR), 2022.



      
[10]

Y. Tay, M. Dehghani, D. Bahri, and D. Metzler, “Efficient transformers: A
survey,” ACM Computing Surveys, vol. 55, no. 6, 2022.



      
[11]

Y.-H. H. Tsai, S. Bai, M. Yamada, L.-P. Morency, and R. Salakhutdinov,
“Transformer Dissection: An Unified Understanding for
Transformer’s Attention via the Lens of Kernel,” Empirical
Methods in Natural Language Processing (EMNLP), 2019.



      
[12]

A. Liutkus, O. Cífka, S.-L. Wu, U. Simsekli, Y.-H. Yang, and G. Richard,
“Relative Positional Encoding for Transformers with Linear
Complexity,” International Conference on Machine Learning (ICML),
2021.



      
[13]

A. Rahimi and B. Recht, “Random features for large-scale kernel machines,”
Annual Conference on Neural Information Processing Systems (NeurIPS),
2007.



      
[14]

A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez,
L. Kaiser, and I. Polosukhin, “Attention Is All You Need,”
Annual Conference on Neural Information Processing Systems (NeurIPS),
2017.



      
[15]

K. M. Choromanski, V. Likhosherstov, D. 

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
- 被拒绝证据：card_6921cfd2351ff038e628e4ff: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_6c9799b66a5cd3b08e242dc9: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_18f480d2b99b0c44ac9a1346: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_1bec23b3697b37e3b95a18b6: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 4 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 5 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 7 次、失败 1 次、未执行 0 项。存在检索执行失败；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- NP-1 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
- NP-2 恢复停止：Configured round limit reached; unresolved evidence remains unresolved.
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

- card_6921cfd2351ff038e628e4ff：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_6c9799b66a5cd3b08e242dc9：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_18f480d2b99b0c44ac9a1346：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_1bec23b3697b37e3b95a18b6：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Self-Similarity-Based and Novelty-based loss for music structure analysis：[https://arxiv.org/pdf/2309.02243](https://arxiv.org/pdf/2309.02243)
- SSM-Net: feature learning for Music Structure Analysis using a Self-Similarity-Matrix based loss：[https://arxiv.org/pdf/2211.08141](https://arxiv.org/pdf/2211.08141)
- Learning Transposition-Invariant Interval Features from Symbolic Music and Audio：[https://arxiv.org/pdf/1806.08236](https://arxiv.org/pdf/1806.08236)
- MIDI-REPA: Improving Text-to-Music Generation with Symbolic Representation Alignment：[https://arxiv.org/pdf/2610.20967](https://arxiv.org/pdf/2610.20967)
- Harmonic Representations in Symbolic Music Transformers are Localized and Controllable：[https://arxiv.org/pdf/2610.15957](https://arxiv.org/pdf/2610.15957)
- Rethinking Music Tokenization: A Semantic Codec toward High-Fidelity LLM Music Generation：[https://arxiv.org/pdf/2609.21240](https://arxiv.org/pdf/2609.21240)
- StepAudio 3 Music Technical Report：[https://arxiv.org/pdf/2609.16034](https://arxiv.org/pdf/2609.16034)
- MusicLayout: Explicit Structural Planning for Controllable Text-to-Music Generation：[https://arxiv.org/pdf/2608.09035](https://arxiv.org/pdf/2608.09035)
- MusiChat: Vibe Composing for Music Creation：[https://arxiv.org/pdf/2607.24873](https://arxiv.org/pdf/2607.24873)
- FlowSonic: Stable Zero-Shot Music Editing via High-Order Trajectory Integration：[https://arxiv.org/pdf/2607.17526](https://arxiv.org/pdf/2607.17526)
- Qwen-Music Technical Report：[https://arxiv.org/pdf/2607.11699](https://arxiv.org/pdf/2607.11699)
- A learning-based method of automatic music transcription：[https://arxiv.org/pdf/2610.39255](https://arxiv.org/pdf/2610.39255)
- RoPE is Dead, Long Live RoPE: Towards Scalable Data-aware Positional Encodings：[https://arxiv.org/pdf/2609.34556](https://arxiv.org/pdf/2609.34556)
- Of All StrIPEs: Investigating Structure-informed Positional Encoding for Efficient Music Generation：[https://arxiv.org/pdf/2504.05364](https://arxiv.org/pdf/2504.05364)
- F-StrIPE: Fast Structure-Informed Positional Encoding for Symbolic Music Generation：[https://arxiv.org/pdf/2502.10491](https://arxiv.org/pdf/2502.10491)
- PerTok: Expressive Encoding and Modeling of Symbolic Musical Ideas and Variations：[https://arxiv.org/pdf/2410.02060](https://arxiv.org/pdf/2410.02060)
- Generating High-quality Symbolic Music Using Fine-grained Discriminators：[https://arxiv.org/pdf/2408.01696](https://arxiv.org/pdf/2408.01696)
- Structure-informed Positional Encoding for Music Generation：[https://arxiv.org/pdf/2402.13301](https://arxiv.org/pdf/2402.13301)
- Symphony Generation with Permutation Invariant Language Model：[https://arxiv.org/pdf/2205.05448](https://arxiv.org/pdf/2205.05448)
- Context-aware Rotary Position Embedding：[https://arxiv.org/pdf/2507.23083](https://arxiv.org/pdf/2507.23083)
- End-to-end Piano Performance-MIDI to Score Conversion with Transformers：[https://arxiv.org/pdf/2410.00210](https://arxiv.org/pdf/2410.00210)
- Dependency Transformer Grammars: Integrating Dependency Structures into Transformer Language Models：[https://arxiv.org/pdf/2407.17406](https://arxiv.org/pdf/2407.17406)
- Self-Supervised Hierarchical Metrical Structure Modeling：[https://arxiv.org/pdf/2210.17183](https://arxiv.org/pdf/2210.17183)
- Learning Hierarchical Metrical Structure Beyond Measures：[https://arxiv.org/pdf/2209.10259](https://arxiv.org/pdf/2209.10259)
- Modelling Symbolic Music: Beyond the Piano Roll：[https://arxiv.org/pdf/1606.01368](https://arxiv.org/pdf/1606.01368)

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
| 任务读取、构建及补正审计 | research-runs/NP-2/T-R2-SEMANTIC-1/attempt-2.json | [查看文件](<../research-runs/NP-2/T-R2-SEMANTIC-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-1/attempt-1.json | [查看文件](<../research-runs/NP-3/T-1/attempt-1.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-COUNT-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-COUNT-1/attempt-2.json>) |
| 任务读取、构建及补正审计 | research-runs/NP-3/T-R2-QUERY-1/attempt-2.json | [查看文件](<../research-runs/NP-3/T-R2-QUERY-1/attempt-2.json>) |

---

> 本报告由 Novelty Multi-Agent Framework 根据论文内容、检索结果及证据分析自动生成。
> 报告中的查新结论应以实际检索到的公开文献为依据。
