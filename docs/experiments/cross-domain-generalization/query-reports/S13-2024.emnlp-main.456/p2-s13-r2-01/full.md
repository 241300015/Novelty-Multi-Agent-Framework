# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | Abstract1 Introduction |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T08:23:58+00:00 |
| 材料所属时间 | 2026-11-30T08:06:53+00:00 至 2026-11-30T08:23:58+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# Evaluating Character Understanding of Large Language Models via Character Profiling from Fictional Works
Xinfeng Yuan♡, Siyu Yuan♡∗, Yuhan Cui♠∗, Tianhe Lin♡, Xintao Wang♠, Rui Xu♠, Jiangjie Chen♠, Deqing Yang♡†
♡School of Data Science, Fudan University
♠Shanghai Key Laboratory of Data Science, School of Computer Science, Fudan University {xfyuan23,syyuan21,xtwang21,ruixu21}@m.fudan.edu.cn {yhcui20,thlin20,jjchen19,yangdeqing}@fudan.edu.cn
## Abstract
Large language models (LLMs) have demonstrated impressive performance and spurred numerous AI applications, in which role-playing agents (RPAs) are particularly popular, especially for fictional characters. The prerequisite for these RPAs lies in the capability of LLMs to understand characters from fictional works. Previous efforts have evaluated this capability via basic classification tasks or characteristic imitation, failing to capture the nuanced character understanding with LLMs. In this paper, we propose evaluating LLMs’ character understanding capability via the character profiling task, i.e., summarizing character profiles from corresponding materials, a widely adopted yet understudied practice for RPA development. Specific

---

## 二、项目科学技术要点

- 提出面向虚构作品角色理解的角色画像评测框架，将画像划分为属性、关系、事件和个性四个维度，并通过事实一致性检查与下游动机识别任务进行内在和外在评估。
- 构建CROSS角色画像数据集：从文学专家提供的SuperSummary书籍摘要、章节摘要和角色分析中整理参考画像，利用GPT-4按四个画像维度重组，并由两名标注者核验关键信息保留情况。
- 提出角色动机识别下游评测任务：给定角色名、四维角色画像、角色决策及动机问题和候选答案，要求模型选择反映该角色动机的答案；其题目围绕具体情境中的角色决策构造，并以人工筛选保障题目质量。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p2-s13-r2-01 |
| 输入来源 | mineru |
| 页数 | 22 |
| 参考文献数量 | 1 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出面向虚构作品角色理解的角色画像评测框架，将画像划分为属性、关系、事件和个性四个维度，并通过事实一致性检查与下游动机识别任务进行内在和外在评估。 | We propose a character profiling evaluation framework for character understanding from fictional works, structuring profiles into four dimensions—attributes, relationships, events, and personality—and evaluating them through factual consistency examination and the downstream motivation recognition task. |
| NP-2 | 构建CROSS角色画像数据集：从文学专家提供的SuperSummary书籍摘要、章节摘要和角色分析中整理参考画像，利用GPT-4按四个画像维度重组，并由两名标注者核验关键信息保留情况。 | We construct the CROSS character profiling dataset by organizing reference profiles from literature experts’ SuperSummary book summaries, chapter summaries, and character analyses, using GPT-4 to restructure them into four profile dimensions and two annotators to verify retention of essential information. |
| NP-3 | 提出角色动机识别下游评测任务：给定角色名、四维角色画像、角色决策及动机问题和候选答案，要求模型选择反映该角色动机的答案；其题目围绕具体情境中的角色决策构造，并以人工筛选保障题目质量。 | We propose a downstream motivation recognition task in which, given a character name, a four-dimensional character profile, a character decision, a motivation question, and candidate answers, a model selects the answer reflecting the character’s motivation; questions are constructed around decisions in specific scenarios and manually filtered for quality. |

最终落盘查新点：3 个。提取、去重及补充的中间轨迹尚无统一的工作区入口；不能由最终点数推断过程已完成。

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
  - `(all:"character profiling" OR all:"character profile") AND (all:"fictional narratives" OR all:"literary characters")`（arxiv；零命中）
  - `(all:"narrative event extraction" OR all:"event ordering") AND (all:"temporal ordering" OR all:"chronological order")`（arxiv；部分成功）
  - `(all:"narrative event extraction" OR all:"event ordering") AND (all:"temporal ordering" OR all:"chronological order") AND (all:"nonlinear narratives" OR all:"narrative understanding")`（arxiv；零命中）
  - `(all:"character motivation" OR all:"motivation recognition") AND (all:"decision making" OR all:"character decisions")`（arxiv；有命中）
  - `(all:"character motivation" OR all:"motivation recognition") AND (all:"decision making" OR all:"character decisions") AND (all:"downstream evaluation" OR all:"extrinsic evaluation")`（arxiv；零命中）
- **NP-2**
  - `(all:"literary character analysis" OR all:"character descriptions") AND (all:"large language models" OR all:"GPT-4")`（arxiv；部分成功）
  - `(all:"literary character analysis" OR all:"character descriptions") AND (all:"large language models" OR all:"GPT-4") AND (all:"structured character profiles" OR all:"character profiling")`（arxiv；有命中）
  - `(all:"unstructured text" OR all:"free-form text") AND (all:"information extraction" OR all:"text structuring")`（arxiv；部分成功）
  - `(all:"unstructured text" OR all:"free-form text") AND (all:"information extraction" OR all:"text structuring") AND (all:"large language models" OR all:"schema-guided generation")`（arxiv；部分成功）
  - `(all:"character profiles" OR all:"character summaries") AND (all:"human evaluation" OR all:"human annotation")`（arxiv；有命中）
  - `(all:"character profiles" OR all:"character summaries") AND (all:"human evaluation" OR all:"human annotation") AND (all:"information completeness" OR all:"factual consistency")`（arxiv；零命中）
- **NP-3**
  - `(all:"character motivation" OR all:"character goals") AND (all:"decision making" OR all:"character understanding")`（arxiv；有命中）
  - `(all:"character motivation" OR all:"character goals") AND (all:"decision making" OR all:"character understanding") AND (all:"multiple choice" OR all:"question answering")`（arxiv；零命中）
  - `(all:"goal inference" OR all:"intention recognition") AND (all:"action understanding" OR all:"plan recognition")`（arxiv；零命中）
  - `(all:"narrative understanding" OR all:"story comprehension") AND (all:"character consistency" OR all:"character reasoning")`（arxiv；有命中）
  - `(all:"narrative understanding" OR all:"story comprehension") AND (all:"character consistency" OR all:"character reasoning") AND (all:"question answering" OR all:"evaluation")`（arxiv；有命中）

### 5.4 任务规划

| 查新点 | 任务 | 类型 | 轮次／attempt | 任务说明 |
| --- | --- | --- | --- | --- |
| NP-1 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-2 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |
| NP-3 | T-1 | literature_search | 1 | 针对该查新点执行英文文献检索。 |

### 5.5 元数据核验来源

arxiv、Crossref、DataCite、DOI.org

以上按实际查询记录列示，用于核验已有文献的标题、作者、DOI 等题录信息，与文献检索范围分别记录。列出来源不代表核验成功；未命中或查询失败也保留来源记录。

---

## 六、检索结果

### 6.1 检索概况

记录 1 轮检索计划，生成 14 张原始证据卡；Validator 通过 10 张，报告采用 10 张，拒绝 4 张。

### 6.2 相关文献

### card_b7e1937a1a4ebb01faeb509e · LexTime: A Benchmark for Temporal Ordering of Legal Events

- 查新点：NP-1
- 主要贡献：提出 LexTime 基准，用于评估大型语言模型在法律文本中的事件时间排序能力；该基准包含来自美国联邦诉状的事件对及其时间关系标注，并据此系统分析模型表现及法律语言特征带来的挑战。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - LexTime: A Benchmark for Temporal Ordering of Legal Events：https://arxiv.org/pdf/2506.04041
    - 引文：We introduce LexTime, the first dataset curated for legal event ordering, enabling the systematic study of temporal reasoning in legal texts.
    - 位置：artifact parsed_d73be6a66dceab333c26b438 chars:6126-6267
  - LexTime: A Benchmark for Temporal Ordering of Legal Events：https://arxiv.org/pdf/2506.04041
    - 引文：LexTime is a dataset built to measure the ability of LMs to perform temporal event ordering on a specific type of language: legal language. Each instance contains:<br>(1) A context paragraph taken from a complaint document.<br>(2) A pair of events, which can be either one implicit event and one explicit event or two explicit events. An event is an occurrence or action triggered by a verb or noun that takes place at a specific time and can be ordered relative to other events based on temporal relationships.<br>(3) A query consisting of a pair of events and a temporal relationship between them, creating a triplet following this template: {event A, TR, event B}.<br>(4) A binary label, yes or no.<br>For instance, in the positive instance shown in Fig. 1, entered a settlement agreement and CompanyX appealed
    - 位置：artifact parsed_d73be6a66dceab333c26b438 chars:7539-8337
  - LexTime: A Benchmark for Temporal Ordering of Legal Events：https://arxiv.org/pdf/2506.04041
    - 引文：We present LexTime, the first benchmark for evaluating temporal event ordering in legal language, and systematically evaluate LLMs’ ability to reason over legal temporal structures. Our findings show that while LLM performance on LexTime is superior to their performance on a narrative text benchmark, the complexities of legal discourse, such as paraphrasing, constrain accuracy. We show that longer input contexts and implicit-explicit event pairs improve model accuracy, offering practical insights for optimizing LLM-based legal NLP applications. Experimental results suggest that further performance improvements could rely on exploiting identified errors and linguistic structure to align models with specialized domain language.
    - 位置：artifact parsed_d73be6a66dceab333c26b438 chars:37734-38469

### card_3f614e4efa2a6c8465ae8981 · STAGE: Tool for Automated Extraction of Semantic Time Cues to Enrich Neural Temporal Ordering Models

- 查新点：NP-1
- 主要贡献：提出 STAGE 系统，以语义框架表示显式文本时间线索，并自动抽取、解析这些线索，将其转化为可供神经模型使用的特征或时间约束；论文还将其与事件时间排序模型结合进行评估。
- 相关性：0.72
- 置信度：0.98
- 来源：
  - STAGE: Tool for Automated Extraction of Semantic Time Cues to Enrich Neural Temporal Ordering Models：https://arxiv.org/pdf/2105.07314
    - 引文：Our central contribution is the development of a novel semantic framework to represent explicit time cues, and a tool that automatically extracts these cues from raw text. Collectively, this framework and tool make up the STAGE (Semantic Temporal Alignment Grammatical Extraction) system.
    - 位置：artifact parsed_7f571ecb48501ceee9ed762a chars:9374-9662
  - STAGE: Tool for Automated Extraction of Semantic Time Cues to Enrich Neural Temporal Ordering Models：https://arxiv.org/pdf/2105.07314
    - 引文：To demonstrate the utility of richer semantic structural information on the downstream task of temporal ordering, we integrate this information into a state-of-the-art ordering model that uses a joint BiLSTM and ILP constraint architecture. We experiment with two integration strategies: (i) incorporating semantic cues as additional features, and (ii) generating new constraints from semantic cues to be enforced in the ILP. Our initial results on two event ordering datasets Chambers et al. (2014); Naik et al. (2019) look promising, showing slight gains from incorporating features and constraints. Additionally, our experiments highlight key issues in semantic information representation and integration, providing clear directions for future research in the computational semantics of time.
    - 位置：artifact parsed_7f571ecb48501ceee9ed762a chars:3416-4211

### card_bca54d3efd514d4741ca7f29 · Do Retrieval Ranking Models Capture Event Order? A Study of Timeline-Constrained Retrieval

- 查新点：NP-1
- 主要贡献：研究时间线约束的文档检索，考察语义检索模型和神经重排器能否捕捉事件间的时间关系，并比较显式保留时间顺序的方法与语义匹配及标准重排器的效果。
- 相关性：0.62
- 置信度：0.97
- 来源：
  - Do Retrieval Ranking Models Capture Event Order? A Study of Timeline-Constrained Retrieval：https://arxiv.org/pdf/2611.04343
    - 引文：Semantic retrieval models aim to match documents to a query's "meaning", yet it remains unclear whether they successfully encode temporal relations between events in their ranking mechanisms. We investigate this question by studying timeline-constrained document retrieval, where a query is an ordered sequence of natural-language event statements while a relevant document should match those events in a compatible temporal progression. We then test whether widely used dense retrievers and neural rerankers capture such constraints, and whether explicitly preserving temporal order improves ranking, using a controlled setting over a novel focused evaluation collection. Experiments show that state-of-the-art semantic retrievers and rerankers provide only limited improvements over lexical
    - 位置：artifact abs_c93fb5d59c704249a64eaf4a chars:0-792
  - Do Retrieval Ranking Models Capture Event Order? A Study of Timeline-Constrained Retrieval：https://arxiv.org/pdf/2611.04343
    - 引文：retrieval, suggesting that their semantic matching capabilities do not reliably capture temporal constraints. We then compare a timeline-aware method with both semantic matching and standard rerankers and find that it yields substantial improvements. This demonstrates that considering temporal order can provide a strong ranking signal in this setting, suggesting future research on improving temporal modeling in semantic retrievers.
    - 位置：artifact abs_c93fb5d59c704249a64eaf4a chars:793-1228

### card_0e0429810983c88e5219a952 · TOC-Bench: A Temporal Object Consistency Benchmark for Video Large Language Models

- 查新点：NP-1
- 主要贡献：提出 TOC-Bench，用于诊断评估视频大语言模型的时间对象一致性；基准将查询对象与逐帧轨迹及结构化时间事件线关联，并通过时间必要性筛选构建经人工验证的问答集。
- 相关性：0.55
- 置信度：0.99
- 来源：
  - TOC-Bench: A Temporal Object Consistency Benchmark for Video Large Language Models：https://arxiv.org/pdf/2605.09904
    - 引文：Video large language models (Video-LLMs) have made strong progress in general video understanding, but their ability to maintain temporal object consistency remains underexplored. Existing benchmarks often emphasize event recognition, action understanding, or coarse temporal reasoning, while rarely testing whether models can preserve the identity, state, and continuity of the same object across occlusion, disappearance, reappearance, state transitions, and cross-object interactions. We introduce TOC-Bench, a diagnostic benchmark for evaluating temporal object consistency in Video-LLMs. TOC-Bench is object-track grounded: each queried subject is linked to a per-frame trajectory and a structured temporal event timeline. To ensure that questions require temporally ordered visual evidence
    - 位置：artifact abs_c00961eed2bf4f8c85c4d3c7 chars:0-795
  - TOC-Bench: A Temporal Object Consistency Benchmark for Video Large Language Models：https://arxiv.org/pdf/2605.09904
    - 引文：rather than language priors, single-frame shortcuts, or unordered frame cues, we design a three-layer temporal-necessity filtering protocol, which removes 60.7% of candidate QA pairs and retains 17,900 temporally dependent items across 10 diagnostic dimensions. From this pool, we construct a human-verified benchmark with 2,323 high-quality QA pairs over 1,951 videos. Experiments on representative Video-LLMs show that temporal object consistency remains a major unsolved challenge, with notable weaknesses in event counting, event ordering, identity-sensitive reasoning, and hallucination-aware verification, even when models perform well on general video understanding benchmarks. These results suggest that object-centric temporal coherence is a key bottleneck for current Video-LLMs, and that
    - 位置：artifact abs_c00961eed2bf4f8c85c4d3c7 chars:796-1594

### card_f34168230ca4b4ffeb377835 · HiMu: Hierarchical Multimodal Frame Selection for Long Video Question Answering

- 查新点：NP-1
- 主要贡献：提出 HiMu，一种无需训练的长视频问答多模态帧选择框架：将查询分解为层级逻辑树，并结合视觉与音频专家信号，通过模糊逻辑自底向上组合，以支持具有时间顺序或跨模态线索的复合问题。
- 相关性：0.35
- 置信度：0.98
- 来源：
  - HiMu: Hierarchical Multimodal Frame Selection for Long Video Question Answering：https://arxiv.org/pdf/2603.18558
    - 引文：Long-form video question answering requires reasoning over extended temporal contexts, making frame selection a critical bottleneck for multi-modal large language models (MLLMs) bound by finite context windows. Within the controlled frame-budget regime that governs practical deployment, prior selectors score frames against a single global query embedding; as a result, compositional multimodal questions that involve temporal ordering or cross-modal cues such as "what happens on screen right after the narrator mentions the reaction?" are flattened into a representation that loses sub-event ordering and modality bindings. We introduce HiMu, a training-free framework for compositional multimodal frame selection. A single text-only LLM call decomposes the query into a hierarchical logic tree
    - 位置：artifact abs_1442d4b6d38c95b4b8bddac1 chars:0-797
  - HiMu: Hierarchical Multimodal Frame Selection for Long Video Question Answering：https://arxiv.org/pdf/2603.18558
    - 引文：whose leaves are atomic predicates, each routed to a lightweight expert spanning vision (CLIP, open-vocabulary detection, OCR) and audio (speech recognition and non-speech sound matching). Expert signals are normalized, smoothed to align across modalities, and composed bottom-up through fuzzy-logic operators that enforce temporal sequencing and adjacency, yielding a continuous per-frame satisfaction curve. Under the standard 16-frame budget on Video-MME, LongVideoBench, and HERBench-Lite, HiMu achieves state-of-the-art accuracy among frame selection methods and improves over uniform sampling across seven diverse MLLMs as a drop-in module, matching the accuracy of uniform sampling at 4x its frame budget, without retraining and without multiple iterative MLLM calls during selection.
    - 位置：artifact abs_1442d4b6d38c95b4b8bddac1 chars:798-1589

### card_4e0496223b83af8de4219461 · TRACE: Trustworthy Reasoning from Acoustic Cues and Evidence

- 查新点：NP-1
- 主要贡献：提出 TRACE 基准，用于诊断大型音频语言模型的可靠性，从任务表现、证据对齐和鲁棒性三个维度评估模型，并通过可控声学场景测试其对事件顺序、计数和事件是否存在的判断。
- 相关性：0.28
- 置信度：0.99
- 来源：
  - TRACE: Trustworthy Reasoning from Acoustic Cues and Evidence：https://arxiv.org/pdf/2610.26894
    - 引文：We introduce TRACE (Trustworthy Reasoning from Acoustic Cues and Evidence), a benchmark for diagnosing the reliability of large audio-language models (LALMs) by revealing when, and under what acoustic conditions these models behave untrustworthily. Existing benchmarks primarily measure whether a model produces the correct answer, but correctness alone cannot determine whether the answer is grounded in acoustic evidence or instead reflects language and contextual priors. TRACE evaluates model behavior along three complementary dimensions: (1) task performance, whether the answer is correct; (2) evidence alignment, whether the model is attending to the audio regions required to answer the question; and (3) robustness, whether answers and attributed evidence respond coherently to controlled
    - 位置：artifact abs_cc6e6c9a5409423bc69ee9c5 chars:0-798
  - TRACE: Trustworthy Reasoning from Acoustic Cues and Evidence：https://arxiv.org/pdf/2610.26894
    - 引文：changes such as event order, overlap, signal-to-noise ratio, or background content. TRACE targets temporal ordering, counting, and event existence, three tasks that remain challenging for current models. We synthesize contextually informed acoustic scenes that allow us to test whether models hallucinate events associated with the context but absent from the audio. This synthesis also allows us to obtain a scalable benchmark for which we know the answers by design. For each scene, we create controlled variants in a programmatic way to stress-test model robustness. We introduce attribution-based metrics that quantify model attention at scale on target events and non-target events. Evaluation across five state-of-the-art models shows that current LALMs often detect where relevant sound
    - 位置：artifact abs_cc6e6c9a5409423bc69ee9c5 chars:799-1592
  - TRACE: Trustworthy Reasoning from Acoustic Cues and Evidence：https://arxiv.org/pdf/2610.26894
    - 引文：evidence occurs, but they do not reliably interpret it, integrate it into the answer, or respond to controlled changes in that evidence. Our benchmark also shows that models still struggle the most with ordering and counting questions.
    - 位置：artifact abs_cc6e6c9a5409423bc69ee9c5 chars:1593-1828

### card_0a67859cf360963bd1898356 · Superposition of dynamics, indefinite causal order, and quantum histories

- 查新点：NP-1
- 主要贡献：本文在 histories theory 框架下区分时间顺序与动力学演化，论证退相干泛函允许动力学的相干叠加，并将特定测量条件下的过程矩阵不定因果序解释为更一般的动力学叠加的一种受限实现；同时区分事件顺序与干预顺序。
- 相关性：0.01
- 置信度：0.99
- 来源：
  - Superposition of dynamics, indefinite causal order, and quantum histories：https://arxiv.org/pdf/2608.16694
    - 引文：The process-matrix formalism describes quantum processes without assuming a fixed global causal order, but the physical meaning of indefinite causal order remains open. We address this question within histories theory, where temporal ordering and dynamical evolution are distinct structures. We show that the decoherence functional admits coherent superpositions of dynamics. In measurement settings, under suitable factorization conditions, these generate process matrices. In the bipartite setting considered here, process-matrix indefinite causal order is thereby identified as an operationally restricted realization of the more general phenomenon of superposition of dynamics. Histories theory also admits a distinct kinematical notion of indefinite order, in which the ordering of physical
    - 位置：artifact abs_b6222446df64e0636ccf8649 chars:0-795
  - Superposition of dynamics, indefinite causal order, and quantum histories：https://arxiv.org/pdf/2608.16694
    - 引文：events is itself a history observable. The resulting distinction between event order and intervention order clarifies the relation between indefinite causal order, quantum dynamics, and spacetime structure.
    - 位置：artifact abs_b6222446df64e0636ccf8649 chars:796-1002

### card_afa4a7f4912109364b6c2f48 · Deep Persona: A Psychologically Grounded Architecture and Evaluation Framework for Role-Playing Agents and Simulations

- 查新点：NP-2
- 主要贡献：提出 Deep Persona 心理学基础角色架构，将角色组织为可观察表达、潜在信念与核心动机等层次，并结合脚本确定性和有限自主性约束角色行为；同时提出用于评估角色对话自然度的框架。
- 相关性：0.55
- 置信度：0.97
- 来源：
  - Deep Persona: A Psychologically Grounded Architecture and Evaluation Framework for Role-Playing Agents and Simulations：https://arxiv.org/pdf/2609.22255
    - 引文：This work offers two main contributions. First, we propose a novel methodology for constructing personas that introduces psychological depth and internal structure beyond flat trait descriptions. Our approach, termed Deep Persona, models a character not only through observable behavior but also through underlying motivations, beliefs, and constraints that govern response generation. By explicitly encoding the factors that shape responses, the resulting agent becomes more consistent, interpretable, and human-like. A strict and comprehensive specification further constrains the agent’s role, interaction boundaries, and permissible actions, reducing hallucinations and the risk of breaking character. In this paper, we include guidelines for eliciting character specifications from domain
    - 位置：artifact parsed_3a1fa845731565f24695522c chars:3680-4473
  - Deep Persona: A Psychologically Grounded Architecture and Evaluation Framework for Role-Playing Agents and Simulations：https://arxiv.org/pdf/2609.22255
    - 引文：Second, we introduce a unique evaluation framework for assessing the realism and naturalness of persona utterances in dialogue. A central component of this framework is inspired by the Autism Diagnostic Observation Schedule (ADOS) Lord et al. (2000), a clinical instrument used to assess social and communicative behavior. We adapt key dimensions of this test into automated metrics capturing pragmatic fluency, joint attention, emotional congruence, and affective diversity. These measures provide a reference-free approach to evaluating the naturalness of LLM-generated dialogue throughout an interaction. In addition, we introduce the Dialogue Naturalness Score (DNS), a statistical measure that quantifies the similarity between model-generated and human dialogue distributions. This is achieved
    - 位置：artifact parsed_3a1fa845731565f24695522c chars:4601-5400

### card_54dbce63cfd5e494bd830863 · DREAM: LLM-based Dynamic Role-playing via Event-Aware Memory Graph

- 查新点：NP-2
- 主要贡献：提出DREAM结构化记忆框架，将非结构化文学文本转化为事件感知记忆图，以支持角色经历的时间排序与因果关联，并构建兼顾稳定人格特征和事件驱动行为变化的动态双粒度角色画像；另提出用于评估时间一致性和长程因果叙事连贯性的TCM基准。
- 相关性：0.76
- 置信度：0.96
- 来源：
  - DREAM: LLM-based Dynamic Role-playing via Event-Aware Memory Graph：https://arxiv.org/pdf/2608.05170
    - 引文：Role-playing agents (RPAs) have emerged as a key application of large language models, enabling immersive and high-fidelity character simulation. Accurate role-playing of established characters requires not only stylistic imitation but also temporally consistent and causally grounded behavioral reasoning. However, existing RPAs primarily rely on static character descriptions and unstructured memory, limiting their ability to maintain long-term narrative and personality coherence. We introduce DREAM, a structured memory framework for role-playing agents inspired by the Activating Event-Belief-Consequence (ABC) cognitive model. DREAM transforms unstructured literary text into an Event-aware Memory Graph (EMG) that organizes character experiences into temporally ordered and causally linked
    - 位置：artifact abs_4f144bf84cf7be2ac5aa4b6c chars:0-797
  - DREAM: LLM-based Dynamic Role-playing via Event-Aware Memory Graph：https://arxiv.org/pdf/2608.05170
    - 引文：event graph. This representation enables the construction of dynamic, dual-granularity character profiles that capture both stable personality traits and event-driven behavioral evolution. We further propose the Temporal Causal Memory (TCM) benchmark to evaluate temporal consistency and long-range causal narrative coherence. DREAM achieves state-of-the-art performance across CoSER, LIFECHOICE, and TCM, outperforming multiple strong baselines. Our approach demonstrates the effectiveness of structured memory in enhancing the interpretability and consistency of role-playing agents.
    - 位置：artifact abs_4f144bf84cf7be2ac5aa4b6c chars:798-1383

### card_264c19d0260c1f452e43d65d · Re:Verse -- Can Your VLM Read a Manga?

- 查新点：NP-3
- 主要贡献：提出 Re:Verse 漫画长篇叙事理解基准，基于跨模态对齐的漫画页面与轻小说文本，评测视觉语言模型的故事生成、角色对话定位与归属、以及时间推理能力，并分析模型在长程叙事连贯性等方面的局限。
- 相关性：0.72
- 置信度：0.96
- 来源：
  - Re:Verse -- Can Your VLM Read a Manga?：10.1109/ICCVW69036.2025.00398
    - 引文：We introduce Re:Verse, a novel benchmark for manga narrative understanding, featuring 308 annotated panels with aligned visual and textual data that enables systematic evaluation of long-form narrative comprehension.
    - 位置：artifact parsed_4047656dd2af3b22119ef303 chars:6646-6862
  - Re:Verse -- Can Your VLM Read a Manga?：10.1109/ICCVW69036.2025.00398
    - 引文：Character Grounding Tasks. Dialogue Extraction and Attribution task requires models to spatially locate text elements, classify their semantic types (dialogue vs. thoughts), and correctly attribute them to characters using visual cues.
    - 位置：artifact parsed_4047656dd2af3b22119ef303 chars:14900-15135
  - Re:Verse -- Can Your VLM Read a Manga?：10.1109/ICCVW69036.2025.00398
    - 引文：Temporal Reasoning Tasks. We frame temporal understanding through objective measures. Next Page Prediction  (NPP)  and Intermediate Page Prediction  (IPP)  evaluates models’ ability to infer missing narrative events by predicting pages that bridge non-consecutive sequences. We predict the 6th and 11th page given the 5 and 10 consecutive prior pages, respectively, for  NPP , and predict the missing page in a 2-missing-2 page and 3-missing-3 page setup for  IPP . Visual Question Answering employs 55 complex questions requiring information across multiple pages.
    - 位置：artifact parsed_4047656dd2af3b22119ef303 chars:15140-15705

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 7 | 有证据 |
| NP-2 | 2 | 有证据 |
| NP-3 | 1 | 有证据 |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | partial | 8 |
| NP-3 | T-1 | completed | 2 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 17 | 17 | 34 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 14 |
| Validator 通过卡 | 10 |
| 最终 accepted 卡 | 10 |
| 拒绝记录 | 4 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_45dd7831c7988179d050b87b | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_af0e4b28731b73e0e009ecbf | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_bd07c4c5094d03dbb196e524 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors |
| card_c5538ad504d3b8c2ba4d2a12 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有卡片中，只有关于时间线约束检索的文献明确支持复杂叙事事件按时间顺序重排这一局部机制；其他涉及事件排序的文献研究法律事件、视频对象、问答或物理过程，不能据此确认角色画像的属性、关系、事件、个性四维组织。没有剩余判断确认生成画像与参考画像的事实一致性比较，或以角色动机识别作为外在评估。各卡片多为局部材料或摘要，未提及这些机制不等于证明其不存在；且没有单篇文献被确认披露目标主张的完整组合。因此目前不足以裁定该查新点的新颖性。 | semantic_evidence | 0 | 24 |
| NP-2 | insufficient_evidence | — | 现有两篇参考文献的单卡判断均为 unknown：Deep Persona 涉及专家访谈及分层角色画像，DREAM 涉及文学文本、事件记忆图和动态画像生成，但已读材料都未确认目标所述的 SuperSummary 来源及许可、GPT-4 对非标准角色分析的四维重组，或两名标注者核验关键信息保留。上述未提及不能视为已证实差异；同时，现有证据也不足以判断是否有单篇文献披露目标特征的完整组合。因此无法据此裁定该查新点的新颖性。 | semantic_evidence | 0 | 15 |
| NP-3 | insufficient_evidence | — | 现有唯一保留的参考文献卡片仅能确认其涉及漫画叙事理解、角色归属及人工标注等相关背景；对角色动机选择任务的完整输入与作答方式、以具体决策构造题目并设置干扰动机选项、以及由两名标注者筛选题目均为未知。局部材料未提及这些机制不能证明其不存在，因此目前既不能确认单篇文献披露了目标特征组合，也不能据此判定该组合具有新颖性。 | semantic_evidence | 0 | 5 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_b7e1937a1a4ebb01faeb509e | completed | usable | 已读材料可用于有限比较：LexTime 明确构建并评测法律文本中的事件时间排序任务，实例包含上下文、事件对、时间关系查询及二元标签，并说明了事件抽取和时间关系标注流程。材料未显示角色画像的四维组织方式，也未显示画像事实一致性评估或角色动机识别任务；其评测对象和任务形式与这些特征不同，但不能据此推断整篇文献不存在相关内容。 |
| card_3f614e4efa2a6c8465ae8981 | completed | partially_usable | 已读材料足以确认 STAGE 将文本中的显式时间线索解析为时间表达，并将其转化为特征或约束，供神经事件时间排序模型使用；也报告了时间表达抽取及下游时间排序评估。材料未确认角色画像的维度组织，也未涉及画像与参考画像的事实一致性评估或角色决策动机识别。 |
| card_bca54d3efd514d4741ca7f29 | completed | partially_usable | 已读摘要及正文片段可用于有限比较：该文研究时间线约束的文档检索，明确描述将文档句子按所述事件的时间顺序重排，并以顺序保持对齐评估事件进程对检索排序的作用。材料未显示角色画像的四维组织，也未涉及画像与参考画像的事实一致性评估或下游动机识别；因此这些方面不能据此判断整篇文献是否披露。 |
| card_0e0429810983c88e5219a952 | completed | partially_usable | 已读材料可用于有限比较 TOC-Bench 的对象轨迹、结构化事件时间线、事件排序任务及时间必要性筛选和人工验证等评测设计；但其对象是视频中的物体，材料未确认角色画像四维组织、复杂叙事角色事件重排，也未涉及画像事实一致性比较或下游动机识别评估。 |
| card_f34168230ca4b4ffeb377835 | completed | partially_usable | 已读摘要及正文片段可确认 HiMu 将视频问句解析为层级逻辑树，并以 Seq 等算子对视频时间线上的事件顺序进行组合；其材料聚焦长视频问答的帧选择。已读内容未显示角色画像的四维组织，也未显示画像事实一致性评估或下游动机识别评估，因此只能用于有限比较，不能据此推及未读全文。 |
| card_4e0496223b83af8de4219461 | completed | partially_usable | 已读摘要可用于有限比较：TRACE 明确评测音频语言模型的任务表现、证据对齐与鲁棒性，并涵盖声学场景中的事件排序、计数和事件存在性判断。摘要未说明角色画像的四维组织、复杂叙事事件重排，也未说明画像事实一致性比较或动机识别评测；因此这些特征与该文的关系仍不能据摘要确定。 |
| card_0a67859cf360963bd1898356 | completed | needs_verification | 已读摘要可确认该文讨论量子 histories theory 中的时间顺序、动力学演化及事件顺序与干预顺序的区分，可用于有限比较其物理语境下的事件顺序概念；摘要未涉及虚构作品角色画像、叙事事件整理、画像事实一致性或角色动机识别评估，相关机制无法据此判断。 |
| card_afa4a7f4912109364b6c2f48 | completed | partially_usable | 已读材料可用于有限比较：该文献说明其角色画像构建依赖领域专家访谈，并将访谈所得的背景、沟通方式、动机、情绪模式及行为轨迹编码进分层提示结构；同时描述了角色层级和交互约束。已读部分未确认SuperSummary来源及研究许可、GPT-4将角色分析重组为指定四维度的流程，或两名标注者核验关键信息保留情况。 |
| card_54dbce63cfd5e494bd830863 | completed | partially_usable | 已读材料可用于有限比较：DREAM明确将文学文本转化为事件感知记忆图，并从图中生成动态角色画像，且说明使用LLM进行多维角色描述合成；但已读内容未确认其材料是否为经许可的SuperSummary专家材料，也未确认GPT-4按指定四维重组或由两名标注者核验源文关键信息保留情况。 |
| card_264c19d0260c1f452e43d65d | completed | partially_usable | 已读材料可用于有限比较：Re:Verse 明确评测长篇漫画叙事理解，并包含对话提取与角色归属、跨页时间推理及视觉问答等任务；其数据由漫画页面、文本标注和轻小说文本对齐构成。已读部分没有说明角色动机候选答案任务的输入机制、以决策为核心并设置干扰动机选项的题目构造，也没有说明由两名标注者筛选生成题目。故可确认其叙事理解评测背景及角色相关任务类型，但这些具体机制仍未知；局部未提及不代表整篇文献没有。 |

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
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-2；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 2：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year | incomplete | manual |
| validate_evidence | NP-3；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | —；— | harness.budget_exhausted | Provider physical request budget exhausted. | incomplete | stop |
| — | NP-1；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| harness.finalize | NP-2；T-1 | harness.budget.per_tool_exhausted | Research exploration budget exhausted; trusted reads remain available for card selection. | incomplete | stop |
| — | NP-2；— | review.missing_features | Task-level supplement trigger: review.missing_features; no novelty verdict is implied. | incomplete | read_artifact |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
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

提出面向虚构作品角色理解的角色画像评测框架，将画像划分为属性、关系、事件和个性四个维度，并通过事实一致性检查与下游动机识别任务进行内在和外在评估。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有卡片中，只有关于时间线约束检索的文献明确支持复杂叙事事件按时间顺序重排这一局部机制；其他涉及事件排序的文献研究法律事件、视频对象、问答或物理过程，不能据此确认角色画像的属性、关系、事件、个性四维组织。没有剩余判断确认生成画像与参考画像的事实一致性比较，或以角色动机识别作为外在评估。各卡片多为局部材料或摘要，未提及这些机制不等于证明其不存在；且没有单篇文献被确认披露目标主张的完整组合。因此目前不足以裁定该查新点的新颖性。  
**置信度：** 0.94  
**报告摘要：** 已有研究分别考察文本事件的时间排序、时间线索抽取及事件顺序评测。例如，LexTime聚焦法律文本事件对的时间关系判断，STAGE将显式时间线索转化为排序特征或约束；时间线约束检索研究还按事件时间顺序重排文档句子并进行顺序保持匹配。视频基准与长视频问答方法也涉及时间事件排序，但研究对象和任务各异。与本查新点相比，这些材料仅支持事件时间处理这一局部相似性，未能确认角色画像的属性、关系、事件、个性四维组织，也未确认生成画像与参考画像的事实一致性比较及角色动机识别评估。现有证据不足以判断该查新点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_544f64e7e6e5f4c1ad0a8a61：已读材料可用于有限比较：LexTime 明确构建并评测法律文本中的事件时间排序任务，实例包含上下文、事件对、时间关系查询及二元标签，并说明了事件抽取和时间关系标注流程。材料未显示角色画像的四维组织方式，也未显示画像事实一致性评估或角色动机识别任务；其评测对象和任务形式与这些特征不同，但不能据此推断整篇文献不存在相关内容。
F1：原文确认 LexTime 从法律文本上下文中抽取事件，并以事件对及其时间关系构成排序查询；这支持其涉及事件时间排序，但未确认角色画像的属性、关系、事件、个性四维结构，也未确认复杂叙事中重排事件并形成角色历史的机制，因此不足以判断该特征。
F2：已读材料描述的评测是依据上下文回答事件对的时间关系，并以排序准确率评估；未确认生成画像与参考画像的事实一致性比较，也未确认以角色决策动机识别作为下游任务，故不足以判断该特征。 (cards: card_b7e1937a1a4ebb01faeb509e)
  - wrk_44e720150a4023bdedfcc6b9：已读材料足以确认 STAGE 将文本中的显式时间线索解析为时间表达，并将其转化为特征或约束，供神经事件时间排序模型使用；也报告了时间表达抽取及下游时间排序评估。材料未确认角色画像的维度组织，也未涉及画像与参考画像的事实一致性评估或角色决策动机识别。
F1：原文说明 STAGE 抽取显式时间线索，并将时间表达转为时间特征或事件间时间约束，用于事件时间排序；这确认了事件时间排序机制，但未说明角色画像的属性、关系、事件、个性四维组织，也未确认复杂叙事中的角色经历重排机制，故不足以判断该特征。
F2：已读材料描述的是时间表达抽取及事件时间排序评估，没有说明生成画像与参考画像的事实一致性比较，也没有角色动机识别任务；因此无法确认该评估机制。 (cards: card_3f614e4efa2a6c8465ae8981)
  - wrk_c4a344690372a0bbb3b25367：已读摘要及正文片段可用于有限比较：该文研究时间线约束的文档检索，明确描述将文档句子按所述事件的时间顺序重排，并以顺序保持对齐评估事件进程对检索排序的作用。材料未显示角色画像的四维组织，也未涉及画像与参考画像的事实一致性评估或下游动机识别；因此这些方面不能据此判断整篇文献是否披露。
F1：正文说明先将文档句子按其描述事件的时间顺序排列，并以顺序保持对齐匹配时间线查询中的事件陈述，确认了复杂叙事事件重排及时间排序这一部分机制；但未确认角色画像按属性、关系、事件和个性四维组织，故仅属部分披露。
F2：已读材料描述的是查询—文档相关性判断及检索排序，没有说明比较生成角色画像与参考画像的事实一致性，也没有说明以动机识别作为下游评估；现有片段不足以确认该特征与参考文献的关系或方法归属。 (cards: card_bca54d3efd514d4741ca7f29)
  - wrk_fb01613a62bb2c34cc7b0636：已读材料可用于有限比较 TOC-Bench 的对象轨迹、结构化事件时间线、事件排序任务及时间必要性筛选和人工验证等评测设计；但其对象是视频中的物体，材料未确认角色画像四维组织、复杂叙事角色事件重排，也未涉及画像事实一致性比较或下游动机识别评估。
F1：原文说明 TOC-Bench 将查询对象关联到逐帧轨迹和结构化时间事件线，并设有事件排序任务及依赖原始时间顺序的筛选；这些是视频对象层面的时间一致性评测机制，未确认角色画像的属性、关系、事件、个性四维结构或复杂叙事中的角色事件重排。
F2：已读材料描述的是基于对象事件记录构造并经规则检查、人工验证的确定性视频问答及其评分；未说明生成画像与参考画像的事实一致性比较，也未涉及以角色动机识别检验画像效用，故不足以判断该特征。 (cards: card_0e0429810983c88e5219a952)
  - wrk_2093f23924d40f98dbd0f589：已读摘要及正文片段可确认 HiMu 将视频问句解析为层级逻辑树，并以 Seq 等算子对视频时间线上的事件顺序进行组合；其材料聚焦长视频问答的帧选择。已读内容未显示角色画像的四维组织，也未显示画像事实一致性评估或下游动机识别评估，因此只能用于有限比较，不能据此推及未读全文。
F1：已读材料说明 HiMu 的 Seq 算子按时间顺序组合视频事件信号，但其对象是问答查询与帧选择；未确认角色画像的属性、关系、事件、个性四维结构，也未确认对复杂叙事事件进行重排并形成角色画像。
F2：已读实验材料描述视频问答帧选择及下游问答表现，未说明生成画像与参考画像的事实一致性比较，也未说明以角色动机识别作为外在评估任务，故无法确认该特征。 (cards: card_f34168230ca4b4ffeb377835)
  - wrk_248874343aff1d59e9a8592b：已读摘要可用于有限比较：TRACE 明确评测音频语言模型的任务表现、证据对齐与鲁棒性，并涵盖声学场景中的事件排序、计数和事件存在性判断。摘要未说明角色画像的四维组织、复杂叙事事件重排，也未说明画像事实一致性比较或动机识别评测；因此这些特征与该文的关系仍不能据摘要确定。
F1：摘要确认 TRACE 涉及声学场景中的事件排序，但未说明角色画像的属性、关系、事件和个性维度，也未确认复杂叙事事件重排及其时间排序机制；仅凭事件排序这一相近任务不足以判断该特征关系。
F2：摘要说明 TRACE 评测任务表现、证据对齐和鲁棒性，但未提及生成画像与参考画像的事实一致性比较，或以动机识别检验画像效用；相关机制及方法归属均无法由已读材料确认。 (cards: card_4e0496223b83af8de4219461)
  - wrk_850a22b4de9d683f41d77252：已读摘要可确认该文讨论量子 histories theory 中的时间顺序、动力学演化及事件顺序与干预顺序的区分，可用于有限比较其物理语境下的事件顺序概念；摘要未涉及虚构作品角色画像、叙事事件整理、画像事实一致性或角色动机识别评估，相关机制无法据此判断。
F1：摘要说明该文在 histories theory 中区分时间顺序与动力学演化，并讨论物理事件顺序；这确认的是量子物理语境中的概念，未说明角色画像的四维组织或复杂叙事事件的重排与时间排序机制，因此不足以判断该特征。
F2：摘要所述内容集中于量子动力学叠加及过程矩阵，没有提及生成画像与参考画像的事实一致性比较，也没有角色动机识别任务；摘要材料不足以判断该文是否披露这些评估机制。 (cards: card_0a67859cf360963bd1898356)

**原文核验证据：**
  - rev_ev_05d6cfc2f777608cf5b6daff · wrk_544f64e7e6e5f4c1ad0a8a61 · parsed_d73be6a66dceab333c26b438 [0, 8000): 
LexTime: A Benchmark for Temporal Ordering of Legal Events



Claire Barale

Affiliation: School of Informatics, University of Edinburgh

  
Leslie Barrett

Affiliation: Bloomberg
{claire.barale, Michael.Rovatsos}@ed.ac.uk  
{lbarrett4, vbajaj11}@bloomberg.net

  
Vikram Sunil Bajaj

Affiliation: Bloomberg
{claire.barale, Michael.Rovatsos}@ed.ac.uk  
{lbarrett4, vbajaj11}@bloomberg.net

  
Michael Rovatsos

Affiliation: School of Informatics, University of Edinburgh



Abstract

    
Understanding temporal relationships and accurately reconstructing the event timeline is important for case law analysis, compliance monitoring, and legal summarization. However, existing benchmarks lack specialized language evaluation, leaving a gap in understanding how LLMs handle event ordering in legal contexts. We introduce LexTime, a dataset designed to evaluate LLMs’ event ordering capabilities in legal language, consisting of 512 instances from U.S. Federal Complaints with annotated event pairs and their temporal relations11
          1
          
          
          
          
          
          
          
        https://zenodo.org/records/17157439. Our findings show that (1) LLMs are more accurate on legal event ordering than on narrative texts (up to +10.5%); (2) longer input contexts and implicit events boost accuracy, reaching 80.8% for implicit-explicit event pairs; (3) legal linguistic complexities and nested clauses remain a challenge. While performance is promising, specific features of legal texts remain a bottleneck for legal temporal event reasoning, and we propose concrete modeling directions to better address them.

  








1 Introduction



Understanding the temporal relationships between events is fundamental for natural language understanding. In the legal domain, temporal reasoning is important for tasks such as case law analysis, contract interpretation, and compliance monitoring. Accurately determining the timeline of events helps assess liability, obligations, and procedural validity. However, the unique linguistic characteristics of legal texts raise questions about the effectiveness of current temporal reasoning approaches.




Language models (LMs) face notable challenges with temporal reasoning due to the complex logic and ambiguities involved, and the necessity to process long contextual dependencies Jain et al. (2023). While several benchmarks exist for temporal reasoning with large language models (LLMs), none focus on specialized languages. Most current research on event extraction and ordering focuses on narratives, such as the Event StoryLine Corpus Caselli et al. (2018), the Fine Grained Temporal Relations Dataset Vashishtha et al. (2019), and the Tracie dataset Zhou et al. (2021a). As a result, LMs’ proficiency in expert types of language, such as legal language, is largely unknown. How do LMs address the unique features of legal language for event ordering?



 Refer to caption 
Figure 1: Legal event ordering task in LexTime: explicit and implicit events (middle) are extracted from a context paragraph (top) and combined into a yes/no question (bottom).


In this work, we conduct the first study targeting temporal event ordering within legal language. Besides its implications for legal work, event ordering is a foundation for downstream legal NLP tasks, such as summarization, drafting, and question-answering. We start by assembling LexTime, a novel dataset composed of 512 instances constructed from labor-related U.S. Federal Complaints (§2). We extract events relevant to both the case and its procedural timeline, providing a structured resource for studying temporal reasoning in legal texts. An example instance from LexTime is shown in Fig. 1.




We show that legal language used in LexTime exhibits specific lexical, syntactic, and discourse characteristics, making it a distinct genre (§3). Since event temporal ordering has been extensively studied in narrative contexts, we use Tracie as a baseline for comparison due to its similarity in task design and focus on event ordering.




Next, we conduct a systematic evaluation of LMs’ ability to perform event ordering, defined as identifying temporal relations between event pairs (§4, 5). Our analysis focuses on key aspects relevant to the legal domain, such as the impact of context length, the distinction between explicit and implicit events, and a comparative study of narrative versus legal language. Following Zhou et al. (2021b), we define an implicit event as one whose trigger is not explicitly stated in the text but can be inferred from the surrounding context, such as negotiated in Fig. 1. A key indicator of the implicit event is that it can be fully entailed from and properly implied by the following explicitly stated events.




Our experiments assess Chain-of-Thought (CoT) prompting Wei et al. (2022), a method previously successful in reasoning over complex and long inputs. However, we find that CoT prompting is ineffective for event ordering, leading to a 3.4% accuracy drop for LexTime compared to standard few-shot prompting, which yields the best accuracy.




Overall, we have three core findings: (1) LLMs show improved performance on legal event ordering in LexTime compared to narrative, achieving enhancements of up to +10.5% (GPT-4o, few-shot). This suggests that legal texts offer clearer temporal structures for models to use. (2) LLMs perform better with longer input contexts (+2.3% for GPT-4 Turbo, few-shot) and with event pairs that include implicit event types. The highest accuracy of 80.8% is achieved when queries contain a pair with one explicit and one implicit event (GPT-4 Turbo, few-shot), surpassing pairs of two explicit events by 2.6% and the overall dataset average by 3.2% (§5). (3) However, linguistic complexities commonly found in legal language contribute to model errors (§6). Features typical of the legal genre are overrepresented in misclassified instances, such as paraphrases (+89% in error samples) and events occurring in subordinate clauses (+84%).




In sum, we make the following contributions:


1. 

We introduce LexTime, the first dataset curated for legal event ordering, enabling the systematic study of temporal reasoning in legal texts.




2. 

We use LexTime to analyze the abilities of large LLMs on legal event ordering, a fundamental task in legal NLP. Our findings reveal that while LLMs achieve higher accuracy on legal texts than narrative texts, their performance is still constrained by linguistic complexities found in legal language.




3. 

We identify effective strategies for improving model accuracy, showing that longer context windows enhance accuracy for large models. In comparison, shorter context windows benefit smaller models, providing practical insights for optimizing model configurations in legal NLP tasks.










2 Datasets



LexTime is a dataset focused on temporal reasoning in legal language, derived from U.S. federal complaints between 2020 and 2024. We randomly sample complaints categorized under the Nature of Suit (NOS) codes beginning with 7, which correspond to labor-related cases22
            2
            
            
            
            
            
            
            
          Complaints are publicly accessible at https://pacer.uscourts.gov/.. For comparison, we use Tracie Zhou et al. (2021b), which consists of short stories and has been curated for the same task, offering a natural choice.




2.1 Task Overview and LexTime Dataset



LexTime is a dataset built to measure the ability of LMs to perform temporal event ordering on a specific type of language: legal language. Each instance contains:
(1) A context paragraph taken from a complaint document.
(2) A pair of events, which can be either one implicit event and one explicit event or two explicit events. An event is an occurrence or action triggered by a verb or noun that takes place at a specific time and can be ordered relative to o
  - rev_ev_6593291a68c11155b6c7b8c8 · wrk_544f64e7e6e5f4c1ad0a8a61 · parsed_d73be6a66dceab333c26b438 [8000, 16000): ther events based on temporal relationships.
(3) A query consisting of a pair of events and a temporal relationship between them, creating a triplet following this template: {event A, TR, event B}.
(4) A binary label, yes or no.
For instance, in the positive instance shown in Fig. 1, entered a settlement agreement and CompanyX appealed are two explicit events taken from the context paragraph, follow is the TR that links them in the query, and the answer (label) to the query according to the context is yes.




Pre-labeling.



We used Mistral-Large-Instruct-2407 to help construct instances and then manually reviewed all generated instances (prompts in Appendix C.2). We employed a prompt-chaining approach to minimize errors that could occur during the multiple steps involved Wu et al. (2022).




We kept paragraphs with at least two -ed tokens (event triggers). We merged every three paragraphs for more context, resulting in an average context paragraph length of 172 tokens. Next, we extracted explicitly mentioned events using an initial prompt. We manually reviewed these to select the most significant case or procedural events. Intermediate cases with ambiguous temporal relations were resolved during this annotation stage through manual review. We then identified five implicit events per paragraph and generated sentences linking events with temporal relationships, indicating whether one event occurred before, at the same time, or after another. All possible TR variations are provided in the last column of Fig. 2. Each TR was reversed to create a contradictory query (e.g., happens after to happens before).




Fig. 2 compares the TR used in LexTime with Allen’s relations Allen (1983), which are foundational to temporal reasoning. We simplify the TR to three categories for practical and theoretical reasons: (1) Strict event order: in legal reasoning, important TRs primarily depend on precedence and causality (e.g., The lawsuit was filed before the hearing), and finer-grained relations like Meets are less relevant. (2) Ambiguous boundaries: Allen’s relations need precise interval boundaries, which are often vague. Simplifying these TRs improves interpretability and consistency and reduces annotation errors. (3) Consistency with Tracie: we employ three key relationships to ensure alignment and facilitate comparison with Zhou et al. (2021b).




Figure 2: LexTime’s temporal relations and their correspondence to Allen’s interval relations Allen (1983).




Label collection.



We manually reviewed the 512 pre-labeled instances and corrected their labels if needed. In total, we found that 23.24% of the samples were wrongly labeled. Among those errors, 54.55% were an error on the temporal relationship, 37.87% on the event extraction, and 7.58% on both. We collect a balanced dataset of 257 instances labeled yes (TR is correct) and 255 instances labeled no (TR is incorrect).








2.2 Tracie Dataset



We randomly selected 512 instances from the Tracie dataset Zhou et al. (2021b) to match the number of samples in LexTime. Tracie contains short story paragraphs and implicit events. We modified the original Tracie dataset to match the format of LexTime by converting instances to a query instead of the original entailment task format. We rerun all experiments as previous benchmarks using Tracie have employed older models Chu et al. (2024).




Figure 3: Comparison of linguistic features in LexTime and Tracie. Values (y-axis) represent the percentage of sentences that contain each feature, indicating its frequency in the text.


Figure 4: Top-10 event triggers in LexTime by frequency (%), showing specialized legal vocabulary.






3 Specific Features of Legal Events



This section examines the linguistic and structural characteristics that differentiate legal language from narrative, using LexTime and Tracie as representative datasets. We show that legal language constitutes a distinct genre characterized by specialized event structures and temporal representations.




Prior work has shown that legal language follows distinct linguistic conventions Yunus et al. (2016), including lengthy nominalized expressions, frequent passive forms, and specialized vocabulary, making its syntactic structure more complex than that of general prose or news texts Kuzman and Ljubešić (2023). In an empirical study of the text in the U.S. Code, Martinez et al. (2024) found higher rates of complex syntactic structures relative to six baseline genres of English. Similarly, Martinez et al. (2022) noted that U.S. case law contains center-embedded clauses at double the rate of other text genres. Guided by the features identified by Yunus et al. (2016), we divide our analysis into: (1) a lexical analysis and (2) a syntax and discourse analysis (Fig. 3).




We employ a combination of methods, each selected for its suitability to a specific feature of interest: (1) named-entity recognition to extract dates; (2) a set of rules and keyword search to extract temporal markers (Appendix A.2); (3) part-of-speech and dependency parsing to extract modal verbs, tense of the verbs, negations; (4) we further the dependency parsing with manual annotation for nominalized events, passive voice, citations, subordinate and conditional clauses.




3.1 Vocabulary



Domain-specific event triggers.



An event trigger is a verb or noun that signals an event, such as filed in filed a lawsuit. In LexTime, event triggers are mostly legal terms (Fig. 4), and they vary significantly from those in Tracie (Appendix A.1). None of the 10 most frequent event triggers overlap between the datasets, and we compute a low lexical overlap of 0.09 using all unique event triggers found in each dataset (Jaccard similarity). Tracie shows a higher diversity of event triggers with a ratio of 0.148 and 701 unique triggers, compared to 0.035 and 403 unique triggers for LexTime (unique triggers divided by the total number of triggers).




Many terms in LexTime have specific meanings that differ from their general usage (semantic shift). For example, charged in legal terms means a formal accusation, while in everyday language, it can refer to charging a phone. In contrast, Tracie includes event triggers that often describe everyday actions (e.g., started, asked).






Precise and explicit temporal cues.



LexTime contains 10.28x more date mentions than Tracie, reflecting reliance on precise and explicit temporal expressions (e.g., on June 4, 2021) and statutory deadlines (e.g., within 30 days of filing). In contrast, narrative texts use vague temporal expressions, as evidenced by fewer dates but a higher occurrence of frequency adverbs (+2.43%, Appendix A.3).






Higher density of temporal markers.



LexTime contains a higher density of temporal markers than Tracie (+3.99%), highlighting a structural and functional difference in the representation of events (Fig. 3).






Frequent use of modalities.



LexTime has 11% more modal verbs than Tracie, except for could, which shows a decrease of -1.96% (Appendix A.4). The use of modalities in legal writing indicates binding obligations (must, shall), permissions (may, can), and advisory language (should). In contrast, narratives employ modality to express uncertainty (could).






Frequent use of negation.



Negation appears 4.73% more frequently in LexTime than in Tracie. This reflects its structural and functional role in legal reasoning (restrictions, prohibitions, and exceptions). LexTime includes double negatives, characteristic of legal discourse. For example:
A decision shall not be invalid solely because of a procedural error.








3.2 Syntax, Discourse, and Tenses



Events in subordinate or conditional clauses.



Subordinate and conditional clause events are more frequent in LexTime than in Tracie (+10.5% and +9.56%). This reflects complex hierarchical dependencies, where an event’s occurrence can depend on another event or condition.






Sentence length and 
  - rev_ev_583f4eeecb60fbdc9bcbe95f · wrk_544f64e7e6e5f4c1ad0a8a61 · parsed_d73be6a66dceab333c26b438 [16000, 24000): event density.



LexTime has longer sentences than Tracie (Fig. 5), averaging 34.72 vs. 8.86 tokens, resulting in higher event density (4.01 vs. 1.60 events per sentence).




Figure 5: Boxplot showing sentence length distributions (in tokens). Median (Med) and quartiles (Q1, Q3) are noted, outliers are excluded for clarity.




Nominalization, passive voice, and paraphrasing.



Legal writing often uses nouns instead of verbs to express events, for instance: The revocation of the contract was issued yesterday. Nominalized events appear in 52.50% of sentences (+50.4% compared to Tracie). Legal texts prioritize nominalization to emphasize outcomes and obligations. They also use the passive voice (+24.76%) and paraphrase reported events (+6.56%) more frequently, enhancing their impersonal and authoritative tone. Passives create implicit event structures by omitting the agent. For example, in The revocation of the contract, the actor is unstated, making it difficult to identify who acted and when.







Setup	
All	
Long Context	
Short Context	
Explicit-Explicit	
Explicit-Implicit	


	
ZS	
1S	
FS	
ZS	
1S	
FS	
ZS	
1S	
FS	
ZS	
1S	
FS	
ZS	
1S	
FS	


GPT-4o	
69.9	
74.9	
77.4	
70.3	
74.6	
77.4	
71.6	
71.2	
77.0	
68.8	
74.8	
76.8	
71.5	
76.9	
79.0	


+CoT	
-	
68.6	
72.6	
-	
69.0	
72.6	
-	
68.7	
73.2	
-	
69.3	
72.7	
-	
69.2	
74.0	


GPT-4 Turbo	
70.2	
75.1	
77.2	
70.1	
76.6	
79.9	
70.1	
73.5	
76.4	
71.0	
76.6	
78.2	
71.1	
74.3	
80.8	


+CoT	
-	
77.6	
74.3	
-	
77.7	
71.3	
-	
70.7	
75.2	
-	
76.0	
73.1	
-	
78.7	
75.0	


Mistral123B	
61.9	
70.1	
73.9	
62.2	
69.6	
70.8	
63.3	
71.6	
77.8	
63.5	
71.5	
74.7	
62.6	
69.6	
73.6	


+CoT	
-	
67.8	
72.4	
-	
62.3	
70.1	
-	
69.6	
74.6	
-	
65.5	
72.0	
-	
68.1	
71.2	


LLaMA 3.170B	
68.9	
72.9	
73.7	
69.9	
70.3	
73.9	
70.1	
71.7	
73.3	
67.8	
70.9	
75.3	
70.5	
73.0	
68.7	


+CoT	
-	
66.1	
69.7	
-	
64.3	
67.3	
-	
69.7	
72.8	
-	
64.4	
68.5	
-	
68.7	
70.2	


LLaMA 3.18B	
51.9	
60.5	
55.9	
51.2	
59.1	
51.1	
51.7	
59.1	
58.4	
57.5	
56.7	
53.7	
52.6	
62.6	
57.3	


+CoT	
-	
48.4	
54.6	
-	
49.9	
55.1	
-	
47.0	
56.1	
-	
49.7	
51.6	
-	
46.7	
60.8	


LLaMA 3.18B (Base)	
49.6	
50.5	
50.2	
50.4	
51.7	
50.0	
49.3	
53.6	
50.3	
49.6	
50.8	
50.1	
47.6	
48.2	
48.8	


+CoT	
-	
52.3	
50.8	
-	
49.9	
53.2	
-	
52.6	
50.9	
-	
53.0	
51.9	
-	
51.7	
52.4	


LLaMA 3.23B	
52.2	
53.5	
51.0	
51.7	
52.3	
47.2	
55.9	
55.1	
51.0	
54.7	
51.2	
51.3	
53.5	
52.6	
51.7	


+CoT	
-	
53.8	
57.2	
-	
53.7	
57.1	
-	
53.0	
55.9	
-	
53.6	
59.5	
-	
49.9	
56.5	


LLaMA 3.23B (Base)	
49.8	
49.5	
49.3	
50.0	
57.6	
47.9	
47.7	
48.7	
48.5	
49.8	
54.9	
49.8	
49.3	
45.8	
45.4	


+CoT	
-	
48.5	
47.5	
-	
48.4	
47.5	
-	
51.1	
50.3	
-	
49.4	
49.3	
-	
47.8	
48.6	


LLaMA 3.21B	
49.9	
47.7	
48.9	
48.7	
48.6	
51.1	
51.6	
48.8	
51.2	
49.6	
48.4	
48.7	
49.8	
46.7	
52.3	


+CoT	
-	
49.9	
50.1	
-	
45.3	
52.1	
-	
45.7	
48.7	
-	
46.7	
50.2	
-	
47.6	
49.0	


LLaMA 3.21B (Base)	
47.5	
52.4	
48.7	
45.4	
52.3	
49.4	
49.8	
49.6	
51.2	
48.1	
50.9	
46.1	
48.8	
48.7	
48.1	


+CoT	
-	
51.0	
51.0	
-	
50.5	
38.5	
-	
51.1	
51.7	
-	
50.5	
50.5	
-	
52.2	
49.3	


Flan-T5780M	
57.2	
56.3	
55.5	
55.3	
54.6	
53.5	
57.4	
58.3	
57.8	
55.3	
54.5	
52.4	
60.4	
59.0	
59.9	


+CoT	
-	
58.2	
55.9	
-	
56.0	
54.3	
-	
59.6	
57.8	
-	
55.3	
54.2	
-	
61.4	
59.0	




Table 1: LexTime experimental results (accuracy) under zero-shot (ZS), one-shot (1S), and few-shot (FS) settings for standard and CoT prompting. All results are averaged on three runs. A gradient-based color scheme highlights higher accuracy scores, with darker shades indicating better performance.




Citations.



Legal texts frequently include citations (23.68% of sentences), anchoring arguments through references to past court decisions and statutes, often encoding past events.






Broader range of verb tenses and speculative events.



In Tracie, most events appear in the simple past (87.62%), while LexTime shows more tense variation, with 24.24% in the present simple and 5.57% in the present perfect
(Appendix A.5). Additionally, speculative events are more common in LexTime (9.83%, +4.1%). Tense variation affects temporal reasoning, as some tenses signal rules and precedents. For instance, the present perfect marks past events with ongoing relevance (e.g., The plaintiff has submitted an appeal).










4 Benchmark Methodology



We conduct evaluations using two different prompt-based approaches: standard prompting and chain-of-thought (CoT) prompting. We perform experiments in zero-shot (ZS), one-shot (1S), and few-shot (FS) settings (3 examples). Prompts and examples can be found in Appendix D.




Standard prompting.



In a ZS setting, the model is prompted to answer a query containing the triplet {event A, TR, event B} based on a context paragraph. In 1S and FS settings, models are provided with one and three examples (context paragraphs and question-answer pairs), respectively.






CoT prompting.



Instructions for CoT prompts are the same as those for standard prompting. CoT prompts guide the LM to reason through steps before giving a final answer. We do not use CoT in a ZS setting, as we consider examples necessary. We manually annotate up to three examples for step-by-step reasoning in 1S and FS settings.






Evaluation.



We evaluate our benchmark using accuracy. The evaluation compares long and short inputs to reflect a key characteristic of legal language (sentence and context length), which captures finer linguistic complexities such as conditional clauses, subordination, and event density. There are 230 paragraphs with fewer than 150 tokens (short) and 282 paragraphs with more than 150 tokens (long). Inspired by Tracie and based on our linguistic analysis, we address the importance of implicit event reasoning in legal NLP. We evaluate the influence of implicit events considering 210 explicit-implicit pairs, compared to 288 explicit-explicit pairs (and 14 implicit-implicit pairs).






Models and experimental setup.



We evaluate a range of popular LMs, including both open-source and proprietary models (Appendix B), spanning from smaller models (LLaMA 3.21B, Flan-T5780M) to larger ones (GPT-4). Proprietary models are accessed through their APIs, non-proprietary models are accessed through HuggingFace and used in lower precision formats (16-bit floating-point and 4-bit quantization).








5 Experimental Results




GPT-4o, GPT-4 Turbo outperform Mistral, LLaMA, and FLAN models across all evaluated prompts and settings.




Experimental results show that LLMs perform better on LexTime than on Tracie, suggesting their ability to tackle some linguistic complexities of legal language. However, §6 will show that these complexities still limit performance.




Across the five studied subsets, GPT-4 Turbo achieves the highest accuracy on LexTime in four cases (up to 80.8% accuracy for explicit-implicit pairs of events), including three in an FS setting and one in a 1S CoT setting (all data). The best accuracy for the short-context subset is obtained by Mistral123B in a FS setting with 77.8%. Overall, CoT appears among the top three results only three times across all categories (all data, long context, and explicit-implicit), suggesting its limited impact on performance in this task.




Compared to GPT-4o, Mistral123B exhibits lower accuracy across all prompts, with performance differences ranging from 0.2% to 8%. LLaMA 3.170B also shows reduced accuracy, with a performance gap between 1% and 3.7%. Flan-T5780M demonstrates a significant decline, with accuracy differences ranging from 10.4% to 21.9%. When considering the other LLaMA models collectively, their accuracy is lower by 14.4% to 28.7%.




Compared to GPT-4 Turbo, Mistral123B shows lower accuracy across all prompts, with differences ranging from 1.9% to 9.8%. LLaMA 3.170B exhibits a decline in accuracy ranging from 1.3% to 11.5%, while Flan-T5780M shows a more significant drop, with differences between 13% and 21.7%. The other LLaMA models collectively show accuracy reductions
  - rev_ev_e44ce044f571debe5a17b06d · wrk_544f64e7e6e5f4c1ad0a8a61 · parsed_d73be6a66dceab333c26b438 [24000, 32000):  ranging from 14.6% to 29.2%.




5.1 Chain-of-Thought in Event Ordering



Figure 6: Performance gap (accuracy) with and without CoT
prompting. Results are averaged from GPT-4, GPT-4 Turbo, LLaMA 3.170B and Mistral123B.



CoT prompting does not improve accuracy for event ordering.




Prior research has demonstrated that CoT prompting can improve a model’s reasoning skills Wei et al. (2022). As illustrated in Fig. 6, CoT prompting does not improve performance for LexTime or Tracie. The best results are achieved using an FS approach with a standard prompt (75.6%). Employing CoT in FS reduces performance by 3.4%. In a 1S setting, we also observe a decrease in accuracy of 3.2%. Similar results are seen with the Tracie dataset. Table 1 shows that these findings hold true regardless of context length and implicit events. This indicates that incorporating elicited reasoning steps did not improve the model’s ability to retrieve temporal relationships, possibly because of the increased prompt length when including multiple examples. Longer prompts may lead to attention dilution — as the prompt length increases, attention is distributed across more tokens, making it harder to distinguish key reasoning steps from less relevant information, as discussed in Shi et al. (2023).






5.2 Impact of Context Length




Larger LMs benefit from longer contexts, smaller LMs perform better with shorter context windows.




GPT-4 Turbo achieves the highest accuracy in long-context settings (79.9%), while Mistral123B performs best in short-context settings (77.8%), both with a FS prompting setup.




For GPT-4o, GPT-4 Turbo, and LLaMA 3.170B, increasing the input context length leads to improved performance, with GPT-4 Turbo achieving up to a 3.5% gain on a FS setting. In contrast, all other evaluated models exhibit higher accuracy with shorter context lengths (below 150 tokens), with Mistral123B demonstrating a 7% improvement and LLaMA 3.18B achieving up to a 7.3% increase. This observation suggests that larger models, such as GPT-4 Turbo, leverage the additional contextual information to capture temporal structures and event relationships, ultimately leading to more accurate predictions. In settings other than FS, we observe that shorter context lengths also enhance performance. Specifically, GPT-4 Turbo achieves a 3.9% improvement with shorter context windows in the CoT few-shot setting, and LLaMA 3.170B demonstrates a performance gain of 5.5%.






5.3 Impact of Implicit Events




GPT-4 Turbo achieves the highest overall accuracy at 80.8% for explicit-implicit pairs, outperforming the best result on the full dataset by +3.2%.




GPT-4 Turbo achieves the highest accuracy across both subsets (78.8% and 80.8%, FS). Several hypotheses may explain why queries containing one explicit and one implicit event achieve higher scores. One possible explanation is due to the dataset structure: implicit events often appear near explicit ones, which may make the temporal relation between the two events more constrained and easier for the model to infer. By contrast, two explicit events can occur in distant parts of the text or be separated by complex subordinate clauses and repeated paraphrases.




GPT-4o, GPT-4 Turbo, and Flan-T5780M yield better accuracy on explicit-implicit event pairs, improving by +2.2%, +2.6%, and +7.5%, respectively, in their FS settings. This suggests that these models are capable of inferring missing temporal information. In contrast, Mistral123B and LLaMA 3.170B perform better on explicit-explicit pairs, achieving improvements of +1.1% and +6.6% in the FS settings. This suggests that these models rely on direct lexical and temporal cues.




When considering all LLaMA models except LLaMA 3.170B, base models exhibit a larger performance improvement on explicit-explicit pairs (+4.7%) compared to explicit-implicit pairs, while we observe a slight decrease with aligned models (-0.4%) — on average across all prompt types. Overall, for the aligned LLaMA models (excluding 70B), the average accuracy for explicit-implicit pairs is 52.6%, compared to 45.6% for base models. This suggests that alignment enhances implicit reasoning capabilities.






5.4 Comparison with Tracie






	
ZS	
1S	
FS	


GPT-4o	
67.0 ( \downarrow  2.9)	
67.4 ( \downarrow  7.5)	
66.9 ( \downarrow  10.5)	


+CoT	
-	
61.8 ( \downarrow  6.8)	
64.0 ( \downarrow  8.6)	


GPT-4 Turbo	
70.8 ( \uparrow  0.6)	
66.5 ( \downarrow  8.6)	
73.1 ( \downarrow  4.1)	


+CoT	
-	
73.6 ( \downarrow  4.0)	
65.9 ( \downarrow  8.4)	


Mistral123B	
63.9 ( \uparrow  2)	
61.1 ( \downarrow  9)	
64.6 ( \downarrow  9.3)	


+CoT	
-	
58.4 ( \downarrow  9.4)	
72.4 ( =  0.0)	


LLaMA 3.170B	
62.3 ( \downarrow  6.6 )	
63.0 ( \downarrow  9.9 )	
66.2 ( \downarrow  7.5 )	


+CoT	
-	
62.0 ( \downarrow  4.1 )	
65.5 ( \downarrow  4.2 )	


LLaMA 3.18B	
53.5 ( \uparrow  1.6)	
54.9 ( \downarrow  5.6)	
52.7 ( \downarrow  3.2)	


+CoT	
-	
54.6 ( \uparrow  6.2)	
56.4 ( \uparrow  1.8)	


LLaMA 3.18B (Base)	
50.0 ( \uparrow  0.4)	
48.9 ( \downarrow  1.6)	
50.1 ( \downarrow  0.1)	


+CoT	
-	
49.5 ( \downarrow  2.8)	
51.8 ( \uparrow  1.0)	


LLaMA 3.23B	
53.4 ( \uparrow  1.2)	
53.5 ( =  0.0)	
53.5 ( \uparrow  2.5)	


+CoT	
-	
51.6 ( \downarrow  2.2)	
51.2 ( \downarrow  6.0)	


LLaMA 3.23B (Base)	
54.2 ( \uparrow  4.4 )	
50.9 ( \uparrow  1.4 )	
50.8 ( \uparrow  1.5 )	


+CoT	
-	
50.8 ( \uparrow  2.3 )	
48.2 ( \uparrow  0.7 )	


LLaMA 3.21B	
50.3 ( \uparrow  0.9)	
50.2 ( \uparrow  2.5)	
51.1 ( \uparrow  2.2)	


+CoT	
-	
49.1 ( \downarrow  0.8)	
49.2 ( \downarrow  0.9)	


LLaMA 3.21B (Base)	
49.4 ( \uparrow  1.9 )	
51.1 ( \downarrow  1.3 )	
51.7 ( \uparrow  3 )	


+CoT	
-	
50.9 ( \downarrow  0.1 )	
45.6 ( \downarrow  5.4 )	


Flan-T5780M	
53.9 ( \downarrow  3.3)	
53.9 ( \downarrow  2.4)	
54.3 ( \downarrow  1.2)	


+CoT	
-	
54.6 ( \downarrow  3.6)	
54.9 ( \downarrow  1.0)	




Table 2:  tracie experimental results (accuracy) under zero-shot (ZS), one-shot (1S), and few-shot (FS) settings for standard prompting and CoT. Top 3 results are in bold. Values in parentheses indicate the absolute difference between LexTime and Tracie.  \uparrow  signifies that accuracy is higher on Tracie compared to LexTime.  \downarrow  indicates that accuracy is lower on Tracie. 



The highest accuracy achieved on Tracie at 73.6% (GPT-4 Turbo) is 4% lower than the highest accuracy on LexTime.




Figure 7: Error analysis for LexTime on 100 misclassified samples from the few-shot setting across
GPT-4, GPT-4 Turbo and LLaMA 3.170B. The left chart shows the TR distribution in the queries, and the right plot categorizes errors by counting features found in the context paragraphs. Takeaway: Reasoning errors are disproportionately associated with the linguistic specificities of legal language identified in §3.


GPT-4o, LLaMA 3.170B, and FLAN-T5 consistently perform better on LexTime across all prompt settings, with improvements of up to 10.5% (GPT-4o, FS). GPT-4 Turbo and Mistral123B generally perform better on LexTime , except in the ZS setting. For the smaller LLaMA models (all except 70B), LexTime outperforms Tracie by up to 6% in the CoT FS setting (LLaMA 3.23B). However, in the 1S CoT, Tracie surpasses LexTime by 6.2%, indicating that task performance varies depending on the prompting strategy.




The accuracy difference suggests distinct challenges between legal and narrative event ordering. One possible explanation for the lower accuracy on Tracie may be longer contexts in LexTime (Fig. 5), which provides more contextual information. A second hypothesis relates to less explicit and potentially more challenging language for temporal reasoning (Fig. 3) in Tracie.








6 Errors Analysis



Building on the linguistic analysis in §3, we manually analyze 100 erroneous predictions by GPT-4, GPT-4 Turbo, and LLaMA 3.170B. Visualization of errors is shown in Fig. 7.




TR in queries.



We analyze the distribution of errors by categorizing according to the thre
  - rev_ev_c551db3309004e6bb69c1b54 · wrk_544f64e7e6e5f4c1ad0a8a61 · parsed_d73be6a66dceab333c26b438 [32000, 40000): e defined temporal relationship types. Errors are evenly distributed between After and Before TRs, with fewer Simultaneous errors. This pattern reflects the initial dataset composition (§2), indicating no bias toward any specific temporal relation type.






Reasoning errors.



We find that reasoning errors are disproportionately associated with the linguistic specificities of legal language identified earlier (§3). Compared to the overall dataset (Fig. 3), errors are associated with a +89% increase in paraphrases, +84% in subordinate clauses, +63% in events not in the past simple tense, +24% in passive voice, +12% in negations and future speculative constructions, +6% in modality markers, and +2% in conditional clauses. This suggests that these linguistic phenomena contribute to the difficulty of event ordering in legal texts.




We analyze the characteristics of context paragraphs that led to errors in event ordering. Several features appear in more than half of the analyzed error cases: subordinate clauses, non-past events, paraphrases, and passive constructions.




(1) Subordinate clauses embed events in hierarchical structures, complicating dependency relations between events. For example:


The applicant Mrs. X learned of the misuse of union funds only in March 2021,
when Mr. Y, the vice president at the time, obtained copies of her weekly expense reports from 2015.


Here, the event queried (obtained copies of her weekly expense reports) occurs within a subordinate clause introduced by when, rather than in the main clause. If we wanted to order the two main events in this sentence (event A as Mrs X learned of the misuse and Event B as Mr Y obtains copies of expense reports), we note that event B in the subordinate clause happens before event A, but occurs later in the sentence. This creates a discrepancy between the order of the words and the actual order of the events.




(2) Events not expressed in the past simple tense are +63% more frequent in LexTime than in Tracie. Tense variation increases temporal complexity, compared to texts where most events occur in the same tense. This is particularly the case when verb tense signals specific legal functions, such as rules, obligations, or precedents – patterns that are less common in generic narratives. Consequently, we hypothesize that models trained primarily on non-legal corpora struggle to interpret these temporal cues.




(3) Legal texts frequently employ paraphrases to increase clarity or restate obligations, which can lead to multiple mentions of the same event.




(4) Passives often obscure the agent or temporal anchor of an event, making it harder for models to determine when an action occurred and who performed it.




While §3 highlighted nominalizations as a key mechanism for presenting events in legal texts, LexTime does not include nouns as event triggers. Nevertheless, noun events appear in the context paragraphs, which explains their presence in the error analysis Fig. 7.




Overall, the error patterns suggest that the linguistic phenomena most characteristic of legal discourse are precisely those that hinder event ordering accuracy with language models. This reinforces the claim that improving legal temporal reasoning requires domain-sensitive modeling.








7 Related Work



Benchmarking LLMs.



Previous datasets and benchmarks Hosokawa et al. (2023); Chen et al. (2021)
study the performance of LLMs on temporal reasoning, showing that those tasks pose a challenge and that the limitations of LLMs in temporal reasoning are not well understood. They show that LMs generally struggle with temporal reasoning, as evidenced by Feng et al. (2023), who demonstrate that LLMs often take random guesses. Jain et al. (2023) show that LLMs perform better on event duration tasks than on event ordering tasks and that reasoning over longer contexts is more difficult, two aspects we study in LexTime.




Qiu et al. (2024) indicate that LLMs lag behind human performance and small-scale but specialized LMs. The performance gap is only marginally reduced by introducing in-context learning, fine-tuning, and CoT prompting. Their analysis shows that current LLMs struggle with having a consistent temporal model due to insufficient exposure during pretraining. We investigate the effectiveness of CoT prompting within the legal domain.






Temporal reasoning and understanding.



Grounding events in a temporal context has a notable history in NLP. Pustejovsky et al. (2005) demonstrated that temporal grounding affects question-answering model quality and defined an event as a situation that occurs or holds true at a specific time point or interval. Recent temporal reasoning benchmarks advanced our understanding of LMs’ capabilities Chen et al. (2021); Hosokawa et al. (2023). However, existing datasets primarily focus on general or narrative texts Zhou et al. (2021a). Temporal reasoning consists of subtasks such as event frequency, duration, or ordering Zhou et al. (2019); Jain et al. (2023). Event ordering is particularly important for constructing timelines in the legal domain. Despite its significance, no prior work has systematically evaluated LMs’ ability to perform temporal event ordering in legal texts.




Existing datasets include several approaches: natural language inference and relation extraction Thukral et al. (2021); Hosokawa et al. (2023); Zhou et al. (2021a), question-answering (QA), such as and MC-TACO Zhou et al. (2019), TimeDial for dialogue settings Qin et al. (2021), TempReason Tan et al. (2023), and TimeQA Chen et al. (2021). Our work is inspired by those methods, framing the task as a simplified QA format with binary labels.








8 Conclusion



We present LexTime, the first benchmark for evaluating temporal event ordering in legal language, and systematically evaluate LLMs’ ability to reason over legal temporal structures. Our findings show that while LLM performance on LexTime is superior to their performance on a narrative text benchmark, the complexities of legal discourse, such as paraphrasing, constrain accuracy. We show that longer input contexts and implicit-explicit event pairs improve model accuracy, offering practical insights for optimizing LLM-based legal NLP applications. Experimental results suggest that further performance improvements could rely on exploiting identified errors and linguistic structure to align models with specialized domain language.






9 Limitations



Our study has several limitations. First, we do not provide a comprehensive evaluation of ambiguous cases, as these are classified and resolved during the annotation stage. Second, the temporal relations scheme is limited to three categories, whereas a more granular approach would be necessary to handle more scenarios and would capture richer temporal distinctions.




The generalizability of our findings is constrained by the specificity of the area of the law and by the size of LexTime (512 samples). While our benchmark represents an initial step in evaluating temporal reasoning in legal texts, it primarily focuses on event ordering. Future research should extend this evaluation to include other temporal reasoning tasks, such as event frequency and duration analysis, to achieve a more comprehensive understanding.






Acknowledgments



The work was completed while Claire Barale was a Bloomberg Data Science Ph.D. Fellow. Experiments have made use of the resources provided by the Edinburgh Compute and Data Facility (ECDF) and the Edinburgh International Data Facility (EIDF).






References



Allen (1983)
J. F. Allen

Maintaining knowledge about temporal intervals.

Communications of the ACM 26 (11), pp. 832–843.

Cited by: Figure 2,
§2.1.


Caselli et al. (2018)
T. Caselli, B. Miller, M. van Erp, P. Vossen, M. Palmer, E. Hovy, T. Mitamura, D. Caswell, S. W. Brown, and C. Bonial

Events and stories in the news: proceedings of the workshop.

In Events and Stories in the News,

Ci
  - rev_ev_b5766efb2435b4ecae43337a · wrk_44e720150a4023bdedfcc6b9 · parsed_7f571ecb48501ceee9ed762a [0, 8000): 
STAGE: Tool for Automated Extraction of Semantic Time Cues to Enrich Neural Temporal Ordering Models



Luke Breitfeller

  
Aakanksha Naik

Affiliation: Language Technologies Institute, Carnegie Mellon University

Affiliation: Rehabilitation Medicine Department, Clinical Center, National Institutes of Health

Email: {mbreitfe,anaik,cprose}@andrew.cmu.edu

  
Carolyn Rosé



Abstract

    
Despite achieving state-of-the-art accuracy on temporal ordering of events, neural models showcase significant gaps in performance. Our work seeks to fill one of these gaps by leveraging an under-explored dimension of textual semantics: rich semantic information provided by explicit textual time cues. We develop STAGE, a system that consists of a novel temporal framework and a parser that can automatically extract time cues and convert them into representations suitable for integration with neural models. We demonstrate the utility of extracted cues by integrating them with an event ordering model using a joint BiLSTM and ILP constraint architecture. We outline the functionality of the 3-part STAGE processing approach, and show two methods of integrating its representations with the BiLSTM-ILP model: (i) incorporating semantic cues as additional features, and (ii) generating new constraints from semantic cues to be enforced in the ILP. We demonstrate promising results on two event ordering datasets, and highlight important issues in semantic cue representation and integration for future research.

  









1 Introduction



The semantics of time has been of interest for decades among semanticists and computational linguists alike. A challenge in NLP tasks that require reasoning about time is that temporal information is encoded at many levels of linguistic analysis. This spectrum includes lexical cues such as prepositions and discourse markers, syntactic constructions related to tense and aspect, time-related adjective and adverbial expressions, and at the extreme, inferences that require abstract reasoning from indirect references, such as past its prime. Temporal reasoning is difficult for neural models because it requires first understanding the time expression and then understanding the interplay between that meaning and the meaning of the surrounding text. For a model to perform reasoning with time expressions like unit conversion and date-time comparison, we must have a method of formalizing this semantic information in a form that is consumable by a neural model. We address this within our proposed framework, which builds on decades of existing exploration into the semantics of time, with a new framing aimed to effectively support contemporary neural approaches. Further, we exhibit the downstream utility of our framework using temporal ordering of events as a demonstration task.




In particular, we present STAGE (Semantic Temporal Alignment Grammatical Extraction), a system that parses time expressions, extracts the semantic meaning, and converts it into representations that can be integrated with neural models. STAGE follows a 3-step process to identify time expressions and align them along a single standardized timeline. We test the performance of STAGE on time expression identification UzZaman et al. (2013a), and observe that its coverage is competitive with state-of-the-art approaches, while providing richer semantic structural information (§5.1).




To demonstrate the utility of richer semantic structural information on the downstream task of temporal ordering, we integrate this information into a state-of-the-art ordering model that uses a joint BiLSTM and ILP constraint architecture. We experiment with two integration strategies: (i) incorporating semantic cues as additional features, and (ii) generating new constraints from semantic cues to be enforced in the ILP. Our initial results on two event ordering datasets Chambers et al. (2014); Naik et al. (2019) look promising, showing slight gains from incorporating features and constraints. Additionally, our experiments highlight key issues in semantic information representation and integration, providing clear directions for future research in the computational semantics of time.






2 Related Work



Our work bridges the world of formal semantic approaches to analysis of time and computational work on neural event ordering.




2.1 Evolution of Temporal Frameworks



Since the body of formal semantic work on time is vast, we highlight papers most relevant to our proposed framework here. A foundational body of work that informed our approach is the framework by Allen and Hayes Allen (1984); Allen and Hayes (1985); Allen (1991). Allen and Hayes (1985) present an axiomatic model of time that expresses time spans as intervals or moments, distinguished by whether these time spans can be broken into smaller constituents or not. Most subsequent work on temporal semantics, including our work, maintains this influential distinction. Our framework builds most directly on the OWL-S ontology Pan and Hobbs (2004), though it shares similarities with others such as Verhagen et al. (2005). Like Pan and Hobbs (2004), it identifies as possible time expressions instants and intervals, which represent moments along a timeline and spans of time, respectively. It also adds ranges, which cover spans of time like intervals, but reference the outer bounds of when the event takes place.




With advances in statistical learning, the field has been slowly shifting its focus away from formal models of semantics, though there have been periodic resurgences and some continuing work in adjacent fields. Some early contemporary formalizations of time can be found in the TimeML annotation scheme Pustejovsky et al. (2003a) and the TimeBank dataset Pustejovsky et al. (2003b). Shared tasks using TimeBank data such as the TempEval 1-3 tasks Verhagen et al. (2007); Verhagen et al. (2010); UzZaman et al. (2013b) motivated much recent work on temporal frameworks and taggers, such as HeidelTime Strötgen and Gertz (2010) SUTime Chang and Manning (2012), and TARSQI, which builds on Verhagen et al. (2005). Finally recent work like the Temporal Event Ontology designed by Li et al. (2020) specifically aimed to
resolve complex temporal reasoning in clinical texts.




While constructing the semantic meaning of time expressions from text is interesting, it also has clear applications for downstream NLP tasks requiring temporal reasoning. We are interested in the application of semantic time extraction for temporal ordering of events within a document.






2.2 Temporal Ordering



Temporal ordering of events has been an active area of research in NLP starting from the development of TimeML Pustejovsky et al. (2003a) and TimeBank Pustejovsky et al. (2003b). In recent years, several new datasets have been proposed for this task Pustejovsky et al. (2003b); Bramsen et al. (2006); Kolomiyets et al. (2012); Do et al. (2012); Cassidy et al. (2014); Reimers et al. (2016); Ning et al. (2018b); Naik et al. (2019); Vashishtha et al. (2019). Many datasets use or build upon the scheme proposed by TimeBank, which represents temporal ordering via TLINKs Setzer (2002). A TLINK expresses the temporal relationship between two events, e.g., event A occurs after event B. We follow the same scheme in this work, and focus on the task of predicting TLINKs between events.




A variety of models have been developed for TLINK prediction, spurred by the TempEval shared tasks. These systems cover a wide range of modeling approaches, such as rule-based systems, trained classifiers and hybrid approaches UzZaman and Allen (2010); Llorens et al. (2010); Strötgen and Gertz (2010); Chang and Manning (2012); Chambers (2013); Bethard (2013a); Chambers et al. (2014); Mirza and Tonelli (2016); Cheng and Miyao (2017); Reimers et al. (2018). Most models were built with a focus on improving performance on TimeBank and/or TimeBank-Dense Cassidy et al. (2014), which suffer from t
  - rev_ev_6977b96f067d0732c85cd0ea · wrk_44e720150a4023bdedfcc6b9 · parsed_7f571ecb48501ceee9ed762a [8000, 16000): wo key issues: (i) heavy focus on TLINKs between events in the same or adjacent sentences, and (ii) large proportion of TLINKs marked vague due to ambiguity. Additionally, models focused on predicting TLINKs between pairs of events independently. This has led to the development of models which ignore important factors such as document-level consistency, document-level cues such as event coreference, etc. There are some notable exceptions to this general trend, which introduce document-level consistency, coreference and causality via integer linear programming (ILP) constraints Bramsen et al. (2006); Chambers and Jurafsky (2008); Denis and Muller (2011); Do et al. (2012); Llorens et al. (2015); Ning et al. (2017); Ning et al. (2018a).




In our work, we develop a temporal ordering model to address the problem of maintaining document-level consistency. Our model extends the dependency parse-based BiLSTM model of Cheng and Miyao (2017) by introducing transitivity and semantic information extracted by STAGE as ILP constraints. The constraints are incorporated during training via a structured support vector machine (SSVM) framework. Our formulation is close to the joint event-temporal model developed by Han et al. (2019), but we do not model event extraction. Instead, we introduce rich semantic information extracted by STAGE.








3 The STAGE System



Our central contribution is the development of a novel semantic framework to represent explicit time cues, and a tool that automatically extracts these cues from raw text. Collectively, this framework and tool make up the STAGE (Semantic Temporal Alignment Grammatical Extraction) system.



 Refer to caption 
Figure 1: Architecture of the STAGE extraction tool


3.1 Semantic Framework



Several temporal logic frameworks and tools have been developed that automatically extract temporal information with good reliability and accomplish some level of semantic normalization. However, older ontologies, which are constructed by hand, guided in a top-down fashion by theoretical insights into language, provide limited coverage and do not scale well to current datasets. Conversely, recent approaches perform well on current datasets while sacrificing some rich semantic information that would be valuable in more rigorous temporal reasoning. Our tool is designed to balance both, maintaining a semantically rich, complex representation of time that is yet standardized enough that it can be extracted automatically from explicit textual time cues in large corpora.




In our work, an explicit textual time cue or “time expression” refers to a contiguous string of text that communicates a concept about time. Depending upon its contextualization, an event time expression can be assigned to one (or more) of the three basic categories of time expressions: instant, interval or range, as shown by the examples below:


• 

“The celebration took place on January 1st, 2001”: instant occurring on 01/01/01.




• 

“People were waiting from January to June”: interval starting in January and ending in June.




• 

“The party will happen sometime in December”: range covering the month of December.




• 

“We should meet for an hour sometime next week”: both an interval lasting one hour and a range covering the next week.













Text
	


Semantic type
	






”four hours”
	


A length of time.
	




”in four hours”
	


An instant with a clear position on a timeline.
	




”for four hours”
	


An interval with clear duration and vague position.
	




”within four hours”
	


A range with clear duration and position that an event occurs for some vague duration and position within.
	



Table 1: Impact of function words on semantic meaning of time expression.


Beyond assignment of expressions to the categories enumerated above, and formalization of the status of temporal expressions not explicitly connected to an event in a discourse, we address the issue of comparison between temporal expressions. The goal is to design our temporal expression ontology such that models can easily learn to make comparisons between time expressions. This approach makes the following specific modifications to the Pan and Hobbs (2004) framework:


1. 

Lengths of time are represented using a standard unit (hours) in order to facilitate comparison between semantic objects that may have been expressed in different units.




2. 

Relative expressions (e.g., “three days ago”) are converted to dates based on document date, when known.




3. 

Intervals/ranges are represented as one (or a combination) of the following properties: starting point, ending point, and length. This better mimics the ways in which humans describe time spans.




4. 

Instead of resolving relationships between time expressions in a rule-based manner as in previous temporal formalisms, we instead represent each temporal expression separately but include representation of associated properties that provide cues for uncovering the relationship between temporal expressions downstream. In this way, individual temporal expressions are somewhat more elaborate than in other recent work (see Table 3) in ways meant to support the event ordering task performed in a subsequent stage.










3.2 Parser



Building on the formalism described in the previous section, STAGE also includes a semantic extraction tool focusing on the identification and arrangement of time expressions along a single standardized timeline. The tool utilizes lexical time cues alongside function words, which were frequently omitted from consideration in published annotation schemes for time expressions (e.g., TempEval-3 Platinum UzZaman et al. (2013a)). But function words have significant impact on the underlying semantic meaning of a time cue; in Table 1 we show how distinct function words change the properties and even type of our semantic representation. We design a context-free semantic grammar to parse time expressions into representations according to the stable correspondence between function words and temporal concepts, such that the results have utility for downstream temporal processing.




STAGE does its extraction and representation work in three steps, separated into three distinct modules shown in Figure 1. The first module produces all potential parses for a time cue. This module takes a text string as input, identifies the words which belong to STAGE’s temporal vocabulary, and applies the STAGE temporal grammar rules. It uses a binary CKY chart parser to efficiently generate all possible parses for each input string, and outputs the full chart. As an example, Figure 2 shows all parse trees produced for the time cue “three days ago”. The trees that do not span the full time cue often resolve to complete (though less semantically specific) time expressions.



 Refer to caption 
Figure 2: Example of first-step STAGE output







Feature
	


Value
	






Is
	


True if the expression represents a single
	




instant?
	


instant
	




Is start interval?
	


True if the startpoint of the time expression is the start of the event, False if a lower bound on the start.
	




Is end
	


True if the endpoint of the time expression
	




interval?
	


is the end of the event, False if an upper bound on the end.
	




Is length interval?
	


True if the length given for the expression is the exact length of the event, False if an upper bound on the length.
	



Table 2: Features constructed by STAGE that can be integrated with neural temporal ordering models.


The second module produces a logical representation of a text string’s underlying semantic information using a set of heuristically-determined semantic rules. It takes as input a set of parse trees. In this paper, we choose from the first module’s output the parse tree spanning the largest subsection of the input which also resolves to one of our three “complete” expression types (instant, interval, or range). The nodes of the parse tree instruct 
  - rev_ev_2e59709e678eb218bf8ce602 · wrk_44e720150a4023bdedfcc6b9 · parsed_7f571ecb48501ceee9ed762a [16000, 24000): the module how to apply the semantic transformations, and the output is a formal semantic representation of the original text string. In the example above, the module behaves as follows:


• 

START: “three days ago”  \longrightarrow  Num(val=3) Unit(val=day) ago




• 

RULE: Num + Unit = Length  \longrightarrow  Num(3) + Unit(day) = Length(num=3,unit=day)




• 

RULE: Length + ago = Instant  \longrightarrow  Length(num=3,unit=day) + ago = Instant(anchor=”present”, dist from anchor=Length(number=3, unit=day))





Our rules allow for complete time expressions to be transformed into other types with infinite recursion. If we change the string to “before three days ago” we would see:


• 

RULE: before + Instant = Interval  \longrightarrow  before + Instant(anchor= …unit=day) = Interval(start=Unknown, end=Instant(anchor=…unit=day), length=Unknown)





The final module takes this high-level logical representation and converts it to a machine-readable form for downstream tasks. Our work integrates semantic information into a neural model, and thus we convert our representation into two different formats: (i) a set of input features, and (ii) constraints dictating the order of certain event-pairs. For our feature set, we identify four key attributes: the time expression’s type, the position on the timeline where it begins, the position where it ends (for an instant, this point is the same as its start), and the expression’s length. We initially render these in a set of 10 features, but based on experimentation, we choose a reduced set of only 4 features, described in Table 2, for the final model presented in this paper. We leave further experimentation to future work. To generate constraints, we examine the start and end points for each event in the pair and heuristically identify pairs for which the relation is certain based on these features alone. The constraint generated pushes the model to prioritize the predicted relation over others for this pair. See example of resulting constraint logic output shown in Figure 3.



 Refer to caption 
Figure 3: Flowchart detailing constraint logic


As a result of the process, the final output for the example input string “three days ago” will be the feature set
 (is\_point=True,start\_is\_int=True,end\_is\_int=True,len\_is\_int=False) . If our dataset included three events, where “three days ago” is linked to event A, and event B takes place “two days ago” while C is “one week ago”, STAGE would also constraints “A before B” and “A after C”.








4 Temporal Ordering System



To test the downstream utility of semantic features and constraints generated by STAGE, we integrate these features/constraints into a state-of-the-art neural model and evaluate it on the task of temporal ordering. The following subsections detail our model architecture and integration strategies.




4.1 Neural Baselines



Figure 4: Architecture of the dependency parse-BiLSTM model used as our baseline


Figure 4 gives a brief overview of the architecture of our baseline model (BiLSTM), which is a re-implementation of the state-of-the-art dependency parse-based BiLSTM model developed by Cheng and Miyao (2017). For each event pair in a document, we compute dependency paths from source and target events to the sentence root, which are then fed to a BiLSTM. For events in different sentences, source and target event sentences are assumed to be connected to a “common root”. Source and target path representations computed by the BiLSTM are fed to an MLP, followed by a softmax layer which predicts the temporal relation.




We also propose an additional neural model (BiLSTM+ILP), which infuses transitivity into BiLSTM as integer linear programming (ILP) constraints in a structured support vector machine (SSVM) framework. We use a similar ILP formulation as Naik et al. (2019). Let  E ,  R  and  P  be sets of events, temporal relations and event pairs respectively( P=\{(e_{i},e_{j})\in E\times E|e_{i},e_{j}\in E,i\neq j\} ). We define an array of binary indicator variables  y , where  y_{<r,i,j>}  indicates whether the relation  r  holds between events  e_{i}  and  e_{j} . Our ILP objective is defined as:




	
 \argmax_{y}\sum_{<e_{i},e_{j}>\in P}\sum_{r\in R}y_{<r,i,j>}p_{<r,i,j>} 	
	
(1)	


subject to the following constraints:




	
 y_{<r,i,j>}\in\{0,1\},\forall(e_{i},e_{j})\in P,\forall r\in R 	
	
(2)	





	
 \sum_{r\in R}y_{<r,i,j>}=1,\forall(e_{i},e_{j})\in P 	
	
(3)	





	
 \displaystyle y_{<r1,i,j>}+y_{<r2,j,k>}-y_{<r3,i,k>}\leq 1, 	
	
(4)	


	
 \displaystyle\forall(e_{i},e_{j}),(e_{j},e_{k}),(e_{i},e_{k})\in P,\forall(r1,r2,r3)\in TC 	
	


where  p_{<r,i,j>}  is the probability that event pair  (e_{i},e_{j})  has label  r . (2) ensures that indicator variables are binary, (3) forces event pairs to be assigned a unique label and (4) imposes transitivity.  TC  denotes the set of transitive relation triples.11
              1
              
              
              
            (“before”, “before”, “before”) form a transitive relation triple as A before B and B before C implies A before C Relation probabilities ( p_{<r,i,j>} ) come from the softmax layer of the BiLSTM. For all event pairs in a document, we use the BiLSTM to compute relation probabilities. Using these scores, we solve the ILP optimization and obtain a set of predictions  y . Given gold predictions  y^{\prime}  and BiLSTM probablities  p , we compute a structured hinge loss using the following formulation:




	
 \displaystyle L(y,y^{\prime}) 	
 \displaystyle=\max(0,\Delta(y,y^{\prime})+\Psi(y,p)-\Psi(y^{\prime},p)) 	
	
(5)	


Here  \Delta(y,y^{\prime})  is a distance measure between the gold and predicted labels. We use Hamming distance in our formulation.  \Psi(y,p)  and  \Psi(y^{\prime},p)  are scoring functions used to compute scores for the gold and predicted labels. We use the same function as the ILP objective for score computation. The main intuition behind the hinge loss formulation is that if the gold labels  y^{\prime}  are not scored higher than the predicted ones  y  (with a margin of  \Delta(y,y^{\prime}) ), there will be a non-zero loss. The objective is to minimize this margin loss.






4.2 Integrating STAGE



Figure 5: Integrated model pipeline.


BiLSTM and BiLSTM+ILP form our neural baselines, and we evaluate the effect of incorporating features/constraints from STAGE on these models. We test two integration strategies. In the first (simpler) strategy, the sets of 4 features per event in the pair are concatenated with representations from the BiLSTM before passing them to the MLP.




In the second strategy, we incorporate STAGE-generated constraints into the ILP formulation. First, we add dummy events representing the time expressions that have been extracted by STAGE to the ILP. Let this set of dummy events be  E_{d} . The ILP now contains new variables for each pair of events  (e_{i},e_{j})  where  e_{i} ,  e_{j}  or both are dummy events from  E_{d} , and the non-dummy event is from the set  E . For each date in  E_{d} , STAGE generates temporal relations between the date and all other events/dates ( \hat{E}=E\cup E_{d} ), following its constraint logic (Figure 3). Empty outputs (i.e., cases where it cannot deduce a relation) from STAGE are ignored. These relations are introduced as ILP constraints in two ways: (i) adding hard constraints, and (ii) adding soft constraints. Adding hard constraints is done by incorporating the following new constraints into the ILP:




	
 \text{if }TP(e_{i},e_{j})=r,\text{ }y_{<r,i,j>}=1 	
	
(6)	


 \forall e_{i}\in E_{d},\forall e_{j}\in\hat{E},\forall r\in R . Note that  TP(e_{i},e_{j})=r  indicates that the temporal parser predicts that  e_{i}  and  e_{j}  have the relation  r . Adding soft constraints is done by editing the ILP objective to add the following term:




	
 \displaystyle Obj_{new} 	
 \displaystyle=Obj_{old}+\alpha\sum_{e_{i}\in E_{d}}\sum_{e_{j}\in\hat{E}}y_{<TP(e_{i},e_{j}),i,j>} 	
	
(7
  - rev_ev_92bf4e29e458032838b72ae5 · wrk_44e720150a4023bdedfcc6b9 · parsed_7f571ecb48501ceee9ed762a [24000, 32000): )	


	
	
 \displaystyle+\Bigg(\frac{1-\alpha}{|R|-1}\Bigg)\sum_{e_{i}\in E_{d}}\sum_{e_{j}\in\hat{E}}\sum_{r\in\hat{R}}y_{<r,i,j>} 	
	


Here  \hat{R}=R-{TP(e_{i},e_{j})} , which is the set of all relations except for the one predicted by STAGE for pair  (e_{i},e_{j}) .  \alpha  is a constant which indicates how much weight we give to the STAGE’s prediction. We set it to 0.9 in our experiments because STAGE is a high-precision system (§5.1).







Model	
TBDense	
TE3	


Size (n)	
250	
158	




HeidelTime	
N/A	
87.7	


SCFG	
N/A	
81.6	


SUTime	
N/A	
91.3	


STAGE (=/+)	
91.2	
86.7	


STAGE (+)	
66.8	
63.2	



Table 3: Comparison of STAGE with other state-of-the-art parsers on temporal expression identification.






5 System Evaluation



5.1 Evaluating STAGE






Dataset	
Train	
Dev	
Test	




TB-Dense	
4032	
629	
1427	


TDD-Man	
4000	
650	
1500	


TDD-Auto	
32609	
1435	
4258	



Table 4: Dataset sizes for TimeBank-Dense and TDDiscourse. Note that we only count event-event TLINKs since our models focus on those.





Symbol	
Relation	




a	
e1 occurs after e2	


b	
e1 occurs before e2	


s	
e1 and e2 are simultaneous	


i	
e1 includes e2	


ii	
e1 is included in e2	


v	
relation of e1 to e2 is ambiguous	



Table 5: Temporal relation set used in the two datasets. Note that TDDiscourse omits the vague relation.





Model	
TB-Dense	
TDD-Auto	
TDD-Man	


	
P	
R	
F1	
P	
R	
F1	
P	
R	
F1	


BiLSTM	
48.6	
48.6	
48.6	
48.6	
45.9	
47.2	
28.9	
27.7	
28.3	


BiLSTM + ILP	
49.3	
49.3	
49.3	
49.5	
46.9	
48.2	
30.9	
30	
30.3	


BiLSTM + FEAT	
47.9	
47.9	
47.9	
48.5	
45.8	
47.1	
29	
27.8	
28.4	


BiLSTM+ ILP + FEAT	
47	
47	
47	
47.6	
45	
46.3	
31.8	
30.5	
31.2	


BiLSTM + ILP + HARD	
48.5	
48.5	
48.5	
48.9	
46	
47.2	
29.1	
27.9	
28.5	


BiLSTM + ILP + SOFT	
48.1	
48.1	
48.1	
48.1	
45.5	
46.8	
31.1	
29.9	
30.5	


BiLSTM + ILP + FEAT + HARD	
47.9	
47.9	
47.9	
49.5	
46.8	
48.1	
30.8	
29.6	
30.2	


BiLSTM + ILP + FEAT + SOFT	
47	
47	
47	
49.1	
46.5	
47.8	
30.8	
29.6	
30.2	



Table 6: Performance of all baselines and proposed models on TimeBank-Dense and TDDiscourse.


We first evaluate the performance of our STAGE system in isolation on the task of identifying temporal expressions from documents. We run our system on TempEval-3 Platinum UzZaman et al. (2013a), a benchmark dataset for temporal expression identification and compare its performance to SOTA time expression extractors such as HeidelTime Strötgen and Gertz (2010), SUTime Chang and Manning (2012) and the synchronous context-free grammar from Bethard (2013b). Model performance is measured using a relaxed string matching metric, where a time expression is considered to match the gold expression if it includes the full string along with additional words that do not change the meaning of the time expression (ex. if the gold annotation was “Monday” and the model output was “the Monday”, this would be considered a match). We use this relaxed match metric because we intend for our temporal extractor to capture the specific way a time cue positions an event relative to each time point. This often results in extraction of longer spans of text including function words, which are typically ignored in gold annotations. In addition to “relaxed match” performance (“STAGE (=/+)”), we also highlight the proportion of cases in which the STAGE output produces a longer time expression than gold annotation (“STAGE (+)”). This indicates that for a large number of cases, STAGE is able to extract richer temporal information as compared to other SOTA parsers. Following are some examples from a qualitative analysis that highlight this richness in expressions extracted by STAGE vs gold annotations:


• 

Gold annotation “December” vs STAGE output “in December”: builds a possible range in December the event must take place within




• 

Gold annotation “the fourth quarter” vs STAGE output “for the fourth quarter” expresses an event lasting the entire quarter




• 

Gold annotation “the day” vs STAGE output “later in the day”, which identifies and links event to a sub-section of the full day





In addition to benchmarking on TempEval-3 Platinum, we also report the performance of STAGE on TimeBank-Dense. The performance scores indicate that STAGE can identify temporal information with very high precision, which motivates us to test its utility for the downstream task of temporal ordering on this dataset.






5.2 Evaluating Temporal Ordering



To demonstrate downstream utility of information extracted by STAGE, we compare the performance of two state-of-the-art neural temporal ordering models (BiLSTM and BiLSTM+ILP), with variants that incorporate features, constraints or both within the neural architecture.




5.2.1 Datasets



To evaluate temporal ordering performance, we use the following datasets:


• 

TimeBank-Dense: 36 English news articles annotated with events and temporal relations using the TimeML annotation scheme Cassidy et al. (2014).




• 

TDDiscourse: Augmentation of TimeBank-Dense, focused on annotating temporal relations between events that are more than one sentence apart Naik et al. (2019). This dataset is divided into two subsets TDD-Auto and TDD-Man, which contain automatically generated and manually annotated relations respectively.





Table 4 shows the training, development and test set sizes for both datasets and table 5 provides an overview of the temporal relations present.






5.2.2 Results and Discussion



Table 6 shows the performance of all models on TimeBank-Dense and TDDiscourse. From the table, we can see that while the BiLSTM baseline is quite strong, our proposed augmentation of incorporating transitivity as ILP constraints (BiLSTM + ILP) further improves performance by 1-2 F1 points. Among the variants which incorporate features and constraints from STAGE, we observe that incorporating features into BiLSTM+ILP achieves the highest performance on TDD-Man, while incorporating both features and hard constraints achieves competitive performance on TDD-Auto. However, none of the feature/constraint combinations improve the performance of the augmented BiLSTM + ILP baseline on TimeBank-Dense. Thus despite accurately extracting rich temporal information (§5.1), integrating it with neural models in a way that improves performance on downstream tasks like event ordering is extremely challenging. The encouraging results on TDDiscourse indicate that the extracted temporal semantic information is valuable, but we believe that the following directions must be explored further to make more significant advances:

Exploring Representation Schemes: Currently, we only incorporate a restricted set of coarse boolean features produced by STAGE. However, STAGE is also capable of generating fine-grained features such as normalized start and end points and length values for temporal expressions. This fine-grained information anchors events on a timeline, and is thus informative for temporal ordering. But our initial experiments on incorporating these values into the feature space caused F1 scores to drop, particularly for models that contain the ILP module. We speculate that adding these features as integers skews neural model probabilities (i.e., produces overconfident predictions), which harms the ILP. Building a temporal mathematics module which produces boolean comparison features using start, end and length values for events in a pair and adding these features into the neural models is an interesting direction to explore. Additionally, our integration strategies so far have not explored the possibility of representing temporal semantic information using the parses produced by STAGE during the first phase. While these parses are less fine-grained, we are interested in studying whether this allows neural models more flexibility in learning when to rely on the semantic framework.

Dynamic Neural/Semantic Integration: Our current strategies for integrating STAGE into neural models are static, i.e., t
  - rev_ev_e60302fc42e4c1870837d12a · wrk_44e720150a4023bdedfcc6b9 · parsed_7f571ecb48501ceee9ed762a [32000, 40000): hey combine the neural and STAGE-produced features in the same manner for all event pairs. Studying whether the neural models and STAGE have different strengths and weaknesses on various categories of event pairs can help in designing a smarter ensembling strategy that learns to modify its reliance on neural/STAGE features depending on event pair type.

While there are several avenues to explore to further improve performance, our results show promise and highlight important issues that arise when integrating neural models with semantic representations, which must be addressed in future work.










6 Conclusion



Temporal reasoning is a challenging task due to the presence of temporal information at various linguistic layers in text. This poses a challenge in building temporal models that extract rich semantic information, which being efficient and high-coverage enough to tackle large corpora. Much of the community has moved away from semantics-driven models, which often involve a lot of domain knowledge and complex inefficient execution pipelines. Our work demonstrates that a tightly-focused, structured semantic framework (STAGE) can be used to identify and extract relevant semantic information with high accuracy. This information can also be integrated with state-of-the-art neural models to improve performance on complex downstream tasks such as temporal ordering. Our initial results show promising improvements, and outline challenges in semantic representation and integration which must be addressed by the community to make further progress on temporal reasoning.






Acknowledgements



The authors would like to thank the anonymous reviewers for their helpful comments on this work. This research was supported in part by the Intramural Research Program of the National Institutes of Health, Clinical Research Center and through an Inter-Agency Agreement with the US Social Security Administration






References



      
Allen (1984)

James F. Allen. 1984.


Towards a general theory of action and time.


Artificial intelligence, 23(2):123–154.



      
Allen (1991)

James F. Allen. 1991.


Time and time again: the many ways to represent time.


International Journal of Intelligent System, 6(4):341–355.



      
Allen and Hayes (1985)

James F. Allen and Patrick J. Hayes. 1985.


A common-sense theory of time.


IJCAI, 85:528–531.



      
Bethard (2013a)

Steven Bethard. 2013a.


Cleartk-timeml: A
minimalist approach to tempeval 2013.


In Second Joint Conference on Lexical and Computational
Semantics (*SEM), Volume 2: Proceedings of the Seventh International Workshop
on Semantic Evaluation (SemEval 2013), pages 10–14, Atlanta, Georgia, USA.
Association for Computational Linguistics.



      
Bethard (2013b)

Steven Bethard. 2013b.


A synchronous
context free grammar for time normalization.


In Conference on Empirical Methods in Natural Language
Processing, page 821. NIH Public Access.



      
Bramsen et al. (2006)

Philip Bramsen, Pawan Deshpande, Yoong Keok Lee, and Regina Barzilay. 2006.


Inducing temporal
graphs.


In Proceedings of the 2006 Conference on Empirical Methods in
Natural Language Processing, pages 189–198, Sydney, Australia. Association
for Computational Linguistics.



      
Cassidy et al. (2014)

Taylor Cassidy, Bill McDowell, Nathanel Chambers, and Steven Bethard. 2014.


An annotation framework for dense event ordering.


Technical report, CARNEGIE-MELLON UNIV PITTSBURGH PA.



      
Chambers (2013)

Nathanael Chambers. 2013.


Navytime: Event and time ordering from raw text.


Technical report, Naval Academy Annapolis MD.



      
Chambers et al. (2014)

Nathanael Chambers, Taylor Cassidy, Bill McDowell, and Steven Bethard. 2014.


Dense event ordering with a multi-pass architecture.


Transactions of the Association for Computational Linguistics,
2:273–284.



      
Chambers and Jurafsky (2008)

Nathanael Chambers and Daniel Jurafsky. 2008.


Jointly combining
implicit constraints improves temporal ordering.


In Proceedings of the 2008 Conference on Empirical Methods in
Natural Language Processing, pages 698–706, Honolulu, Hawaii. Association
for Computational Linguistics.



      
Chang and Manning (2012)

Angel X Chang and Christopher D Manning. 2012.


Sutime: A library for recognizing and normalizing time expressions.


In Lrec, volume 2012, pages 3735–3740.



      
Cheng and Miyao (2017)

Fei Cheng and Yusuke Miyao. 2017.


Classifying temporal
relations by bidirectional lstm over dependency paths.


In Proceedings of the 55th Annual Meeting of the Association
for Computational Linguistics (Volume 2: Short Papers), pages 1–6,
Vancouver, Canada. Association for Computational Linguistics.



      
Denis and Muller (2011)

Pascal Denis and Philippe Muller. 2011.


Predicting globally-coherent temporal structures from texts via
endpoint inference and graph decomposition.


In Twenty-Second International Joint Conference on Artificial
Intelligence.



      
Do et al. (2012)

Quang Do, Wei Lu, and Dan Roth. 2012.


Joint inference for
event timeline construction.


In Proceedings of the 2012 Joint Conference on Empirical
Methods in Natural Language Processing and Computational Natural Language
Learning, pages 677–687, Jeju Island, Korea. Association for Computational
Linguistics.



      
Han et al. (2019)

Rujun Han, Qiang Ning, and Nanyun Peng. 2019.


Joint event and
temporal relation extraction with shared representations and structured
prediction.


In Proceedings of the 2019 Conference on Empirical Methods in
Natural Language Processing and the 9th International Joint Conference on
Natural Language Processing (EMNLP-IJCNLP), pages 434–444, Hong Kong,
China. Association for Computational Linguistics.



      
Kolomiyets et al. (2012)

Oleksandr Kolomiyets, Steven Bethard, and Marie-Francine Moens. 2012.


Extracting narrative timelines as temporal dependency structures.


In Proceedings of the 50th Annual Meeting of the Association
for Computational Linguistics: Long Papers-Volume 1, pages 88–97.
Association for Computational Linguistics.



      
Li et al. (2020)

Fang Li, Jincheng Du, Yongqun He, Hsing-Yi Song, Mohcine Madkour, Guozheng Rao,
Yang Xiang, Y. Luo, H.W. Chen, S. Liu, and L. Wang. 2020.


Time event ontology (teo): to support semantic representation and
reasoning of complex temporal relations of clinical events.


Journal of the American Medical Informatics Association,
27(7):1046–1056.



      
Llorens et al. (2015)

Hector Llorens, Nathanael Chambers, Naushad UzZaman, Nasrin Mostafazadeh, James
Allen, and James Pustejovsky. 2015.


Semeval-2015 task
5: Qa tempeval - evaluating temporal information understanding with question
answering.


In Proceedings of the 9th International Workshop on Semantic
Evaluation (SemEval 2015), pages 792–800, Denver, Colorado. Association for
Computational Linguistics.



      
Llorens et al. (2010)

Hector Llorens, Estela Saquete, and Borja Navarro. 2010.


Tipsem (english and
spanish): Evaluating crfs and semantic roles in tempeval-2.


In Proceedings of the 5th International Workshop on Semantic
Evaluation, pages 284–291, Uppsala, Sweden. Association for Computational
Linguistics.



      
Mirza and Tonelli (2016)

Paramita Mirza and Sara Tonelli. 2016.


On the contribution of
word embeddings to temporal relation classification.


In Proceedings of COLING 2016, the 26th International
Conference on Computational Linguistics: Technical Papers, pages 2818–2828,
Osaka, Japan. The COLING 2016 Organizing Committee.



      
Naik et al. (2019)

Aakanksha Naik, Luke Breitfeller, and Carolyn Rose. 2019.


TDDiscourse: A
dataset for discourse-level temporal ordering of events.


In Proceedings of the 20th Annual SIGdial Meeting on Discourse
and Dialogue, pages 239–249, Stockholm, Sweden. Association for
Computational Linguistics.



      
Ning et al. (2017)

Qiang Ning, Zhili Feng, and Dan Roth. 2017.


A structured
learning approach to temporal re
  - rev_ev_21f6d0f82273c1c23808eb65 · wrk_c4a344690372a0bbb3b25367 · parsed_394a15ba0f32ef2fcc69499f [0, 8000): 
Do Retrieval Ranking Models Capture Event Order? 

A Study of Timeline-Constrained Retrieval



Alon Eirew

Affiliation: Computer Science Department, Bar-Ilan University

Email: alon.eirew@gmail.com

  
Lidan Avisar

Affiliation: Efi Arazi School of Computer Science, Reichman University

Email: kfir.bar@runi.ac.il

  
Kfir Bar

Affiliation: Efi Arazi School of Computer Science, Reichman University

  
Ido Dagan

Affiliation: Computer Science Department, Bar-Ilan University



Abstract

    
Semantic retrieval models aim to match documents to a query’s “meaning”, yet it remains unclear whether they successfully encode temporal relations between events in their ranking mechanisms. We investigate this question by studying timeline-constrained document retrieval, where a query is an ordered sequence of natural-language event statements while a relevant document should match those events in a compatible temporal progression. We then test whether widely used dense retrievers and neural rerankers capture such constraints, and whether explicitly preserving temporal order improves ranking, using a controlled setting over a novel focused evaluation collection. Experiments show that state-of-the-art semantic retrievers and rerankers provide only limited improvements over lexical retrieval, suggesting that their semantic matching capabilities do not reliably capture temporal constraints. We then compare a timeline-aware method with both semantic matching and standard rerankers and find that it yields substantial improvements. This demonstrates that considering temporal order can provide a strong ranking signal in this setting, suggesting future research on improving temporal modeling in semantic retrievers.

  








1 Introduction


 Refer to caption 
Figure 1: Given a timeline query and a chronologically ordered timeline of events extracted from a candidate disaster report, relevance requires both semantic support for all query statements and consistency with their temporal order. The top candidate is relevant because its events progression aligns with all query statements in an order-preserving manner, while unrelated sentences are skipped. The bottom candidate, although supports the same events, is inconsistent with the progression specified by the query timeline.


Semantic retrieval models (Manning et al., 2008; Robertson and Zaragoza, 2009) aim to move beyond lexical overlap by assigning high relevance to documents that match the query with respect to its abstract concepts, and the relationships between them. In this paper, we focus on information needs that specify temporal relations between events. For example, a user may seek reports describing a natural disaster followed by infrastructure damage, population displacement, and the subsequent delivery of aid. A document that discusses all these events may be topically and semantically relevant, yet fail to satisfy the information need if its event timeline contradicts the required progression. This distinction is difficult for standard retrieval and reranking models, which primarily capture topical relevance or local semantic compatibility Ye et al. (2025); Han et al. (2025).




Such timeline-constrained information needs arise across several domains. In healthcare, patient records describe trajectories of diagnoses, treatments, medications, and outcomes. Retrieving prior cases with comparable clinical courses aids prognosis and treatment planning (Wang et al., 2024b). In law-enforcement and investigative settings, reports of incidents such as kidnappings, assaults, or murders may be compared to identify related cases and recurring temporal patterns indicative of a common modus operandi.




In this work, we investigate whether retrieval and reranker models can capture temporal relations expressed in queries and whether explicitly modeling these relations improves retrieval performance. Our setting consists of a collection of full documents, and timeline queries expressed as ordered sequences of natural-language statements, each describing an event within a broader progression. Given such a query, the task is to rank documents according to both whether they support the specified events and whether those events unfold in a temporal progression compatible with the order expressed in the query (illustrated in Figure 1). In this context, we address two research questions:




RQ1: How effectively do semantic retrievers and rerankers capture temporal relations between query events? We compare dense retrieval and neural reranking models with lexical retrieval. The results show that state-of-the-art retrieval (and reranking) models provide only limited improvements over lexical retrieval, indicating that their semantic matching capabilities do not effectively capture the temporal constraints that determine relevance.




RQ2: Does preserving temporal order improve reranking performance? We introduce an order-preserving alignment method and show that enforcing temporal order substantially outperforms standard reranking models.




To support this investigation, we make the following contributions:11
            1
            
            
            
          All experimental code, LLM prompts, and data will be made publicly available.





• 

We formulate a controlled setting for timeline-aware text retrieval and construct a focused evaluation collection using a decomposed protocol that separately assesses statement-level semantic support and temporal consistency (§3).




• 

We systematically evaluate and compare
lexical and dense retrieval, as well as neural reranking, under timeline-aware conditions, thereby isolating the contribution of explicitly preserving temporal order (§4)




• 

We show that order-preserving alignment significantly outperforms both standard retrievers and rerankers, demonstrating the specific contribution of explicit temporal-order preservation (§5).










2 Related Work



Neural retrieval and reranking models aim to capture semantic compatibility beyond lexical overlap. However, strong performance on conventional retrieval benchmarks does not necessarily imply sensitivity to the specific semantic relations that determine relevance. Controlled evaluations have shown that neural retrieval models can struggle with constraints expressed through negation or natural-language instructions (Weller et al., 2024; Weller et al., 2025). More closely related to our setting, Ye et al. (2025) find that general retrieval models often neglect the sequence structure of procedural documents. These findings motivate our investigation of temporal relations as a focused test of whether semantic retrieval models capture relational constraints expressed in queries.




Temporal information has long been studied in information retrieval. Prior temporal-IR approaches incorporate signals such as publication time, recency, temporal expressions, and a query’s temporal intent (Anand et al., 2012; Campos et al., 2014; Han et al., 2025). These approaches primarily model when information or documents are relevant. In contrast, we examine whether the internal progression of events described by a document is compatible with the temporal relations expressed in a natural-language query.




Event timelines have also been studied in timeline extraction and temporal-relation modeling (Rogers et al., 2024; Wang et al., 2024b; Eirew et al., 2025; Homburger and Bar, 2025), timeline summarization (Pratapa et al., 2023; Hu et al., 2024; Zhang et al., 2025a), and temporal reasoning and question answering (Tan et al., 2023; Luo et al., 2025). These tasks generally assume that the relevant source documents have already been identified and seek to extract, organize, summarize, or reason over their temporal information, rather than use event order to rank documents.




The closest line of research combines retrieval with timeline or event-sequence modeling. Chieu and Lee (2004) retrieve query-relevant event sentenc
  - rev_ev_4ea8d57a20afcff41f67f632 · wrk_c4a344690372a0bbb3b25367 · parsed_394a15ba0f32ef2fcc69499f [8000, 16000): es and organize them into a timeline. Gupta et al. (2022); Gupta et al. (2025) retrieve structured continuous-time sequences of timestamped events, while Liu and Quan (2025) retrieve such sequences from textual descriptions. These settings retrieve individual event sentences or structured timestamped sequences. We instead rank full, unstructured documents according to both semantic support for the query events and consistency with their specified temporal progression.






3 Study Setting and Evaluation Dataset



We introduce a controlled evaluation framework that separates semantic support for individual query events from compatibility with their specified temporal progression. We formalize timeline-constrained relevance (§3.1), describe the relevance assessment protocol used to construct and validate the collection (§3.2), and present the collection and its validation (§3.3–3.4).




3.1 Timeline-Constrained Retrieval Setting



To study the contribution of temporal order to document ranking, we represent a timeline query as an ordered sequence of natural-language statements,  q=(q_{1},\ldots,q_{m}) , where each  q_{i}  describing an event—a real-world occurrence or change of state, such as infrastructure damage, displacement, or aid delivery. The query statements are arranged according to the required chronological progression. Given a document collection  D=\{d_{1},\ldots,d_{n}\} , the objective is to rank the candidate documents according to how well the document internal event timelines align with the progression specified by  q .




Importantly, temporal-order consistency is defined over the chronological relations between events, rather than the textual order in which those events are mentioned. Documents frequently describe events non-chronologically. For example, in the sentence “The investigation found that food poisoning was the cause of the sickness,” the investigation is mentioned before the poisoning and sickness, although both occurred earlier in time. Therefore, a relevant document need not provide evidence for  q_{1},\ldots,q_{m}  in the same textual order as the query statements. Instead, the timeline extracted from the document—in our example, poisoning  \rightarrow  sickness  \rightarrow  investigation—must support the query timeline (illustrated in Figure 1).




Following standard information-retrieval evaluation (Manning et al., 2008), we define binary relevance. A query–document pair is considered Relevant if it satisfies two conditions:




Semantic support. every query statement is supported by evidence somewhere in the document under a textual entailment criterion (Dagan et al., 2006). In our setting, evidence from the document serves as the premise, and a query statement serves as the hypothesis. The evidence Supports the query statement if it entails that the statement is true, and is labeled NotSupported if it either entails that the statement is false (i.e., contradicts), or if it does not provide sufficient information to determine whether the statement is true or false (i.e., neutral) (illustrated in Figure 2 (2b.)).




Temporal consistency. the temporal ordering (timeline) of the supported events in the document is consistent with their ordering in the query. We adopt a broad definition of temporal consistency: for any two consecutive query statements  q_{i}  and  q_{i+1} , a document is considered temporally consistent if the corresponding evidence appears in the same temporal order, simultaneously, or when their temporal relation is ambiguous or cannot be determined from the provided context. Only documents in which the evidence clearly contradicts the query ordering, that is,  q_{i+1}  precedes  q_{i} , are considered temporally inconsistent.




This definition differ from topical retrieval: a document may mention the same types of events as the query, but still be irrelevant if the events appear in an incompatible temporal order (Figure 1).






3.2 Query–Document Relevance Assessment



Assessing timeline relevance is hard because it couples two conditions: statement-level semantic support and global order consistency.
We therefore operationalize the relevance definition through a query–document assessment protocol, illustrated in Figure 2.
Given a timeline query and a candidate document, we first derive a natural-language timeline of the events described in the document.
We then assess each query statement independently under an entailment-style framework: for each statement, we identify the relevant text segment from the derived document timeline as evidence, and assign a statement-level label indicating whether the evidence supports, is neutral toward, or contradicts the statement.
Finally, determine whether the chronological relations among the supported events are compatible with the event progression specified by the query.




We use this assessment protocol in two ways.
We apply it with a strong LLM to label our evaluation collection (§3.3), and again during human validation (§3.4) to assess the quality of the generated labels.



 Refer to caption 
Figure 2: 
Query–document relevance assessment protocol. The protocol is detailed in §3.2. In this example, we use “…” to indicate sentence fragments trimmed to fit within the figure.




3.3 Evaluation Collection



We construct an evaluation collection from disaster reports published on ReliefWeb, comprising a document corpus, a set of timeline queries, and query--document relevance judgments.22
              2
              
              
              
            https://reliefweb.int/, a service of the United Nations Office for the Coordination of Humanitarian Affairs (OCHA) that collects and disseminates information about humanitarian crises and disasters. The dataset is licensed under CC BY 4.0.
We select ReliefWeb because it provides a large, public collection of real-world reports describing evolving disaster events. Comparable documents from domains such as healthcare, law, and criminal investigations are difficult to obtain because of privacy, legal, and confidentiality constraints.




Document collection.



Starting from 108,841 ReliefWeb documents, we use the collection metadata to identify disaster-related reports and an LLM-based filter to retain those centered on a single major disaster sequence (e.g., a storm followed by flooding, displacement, and relief efforts). We exclude regional updates and summaries of multiple unrelated events to isolate reports with a coherent event timeline and reduce ambiguity in both timeline extraction and relevance assessment (Appendix A.1). This process yields 6,145 documents suitable for timeline-aware retrieval evaluation.






Query generation.



To construct the queries, we prompt GPT-5.2 OpenAI (2025) to generate bullet-point timelines from a random sample of 200 documents,
instructing it to avoid specific identifiable entities, such as locations, dates, times, and names (the full prompt is provided in Appendix E).
We manually review the generated queries and filter out those containing fewer than three timeline statements or more than ten, since in our preliminary experiments such queries tended to yield either too few or too many relevant documents. Finally, we assess the generated queries for quality and uniqueness, removing redundant and low-quality queries, including cases where event-specific information was leaked.
The resulting collection contains 66 timeline queries.






Relevance judgment construction.



To operationalize our general relevance-assessment protocol (§3.2; Figure 2, Part 2) for LLM-based annotation, we construct a detailed prompt for GPT-5.2 (Appendix E, Figure 14). The prompt first instructs the model to derive an event timeline from each document using instructions adapted from Eirew et al. (2025). It then assesses each query statement  q_{i}  against the events in the derived document timeline. For each  q_{i} , the model produces a tuple  (\ell_{i},e_{i},r_{i})
  - rev_ev_1797210baf19a35fc353e4bf · wrk_c4a344690372a0bbb3b25367 · parsed_394a15ba0f32ef2fcc69499f [16000, 24000):  , where  \ell_{i}  is a statement-level entailment label,  e_{i}  is cited evidence from the document, and  r_{i}  is an explanation for the  \ell_{i}  judgment. Based on these statement-level assessments, the model assigns an overall relevance label  y(q,d)  to the candidate query–document pair by determining whether all query statements are supported by document evidence and whether the document timeline is temporally consistent with the query timeline.




To verify that the LLM output is complete and grounded in the source document, we parse each response into a structured object and check that: (i) exactly one assessment is provided for every  q_{i} ; (ii) no assessment is introduced for a statement that does not appear in  q ; and (iii) every cited evidence sentence  e_{i}  can be matched to the original document  d .33
                3
                
                
                
              Evidence sentences are verified using fuzzy matching implemented with RapidFuzz (Leite and Vaconcelos, 2024). If any check fails, we regenerate the assessment for that query–document pair. Appendix E, Figure 12–13, provides a qualitative hard-negative example.








3.4 Collection Statistics and Validation



Overall, the evaluation collection comprises 66 timeline queries: 50 test queries and 16 development queries, with an average of six statements per query. After excluding the 66 source documents used to generate the queries, the document corpus contains 6,079 ReliefWeb disaster reports spanning 15 disaster categories. The gold relevance judgments comprise 234 relevant and 400,980 irrelevant query--document pairs, corresponding to an average of 3.5 relevant documents per query. The documents contain an average of 500 words.44
              4
              
              
              
            Additional dataset statistics are provided in Appendices A.2 and E.




To assess the validity of our LLM-generated labels, we conducted the following assessments:
For statement-level consistency, we randomly sampled 70 query–document pairs comprising 426 query statements. We then regenerated the annotations using the same relevance assessment protocol (§3.2) and evaluated model consistency. The model changed its statement-level verdict (Figure 2 (2b.)) in only 3% of the cases.
We further evaluated the temporal-order consistency of the LLM by modifying one timeline statement in 25 queries. We ensured that each modified timeline remained plausible and could represent a realistic alternative unfolding of a similar event (for example, by replacing query statement (2) with query statement (3) in Figure 1). We then re-evaluated the originally relevant reports, yielding 70 re-examined pairs. The model reversed its final relevance verdict in 86% of these cases, confirming that the order in which sentences are presented has a meaningful impact.
We analyze the unchanged cases in Appendices A.3, and E; most involve ambiguous temporal relations, which are treated as consistent under our definition (§3.1).




Finally, two authors independently annotated 50 randomly selected query–document pairs for validation, using the relevance assessment protocol (§3.2), including 25 positive examples and 25 hard negatives, where all query statements were supported but the model judged the pair as Irrelevant due to a temporal-order mismatch with the query. The authors showed high inter-annotator agreement, with Cohen’s  \kappa=0.83 . Agreement with the LLM-generated labels was also substantial, with Cohen’s  \kappa=0.8  for each annotator compared against the LLM labels.








4 Temporal Order in Document Ranking



Our framework compares two alignment conditions that share the same statement–sentence compatibility scores and differ only in whether matches must preserve the query progression. Because textual document narratives
may not reflect event chronology, we first temporally order each document (§4.1), compute pairwise compatibility scores (§4.2), and apply either order-preserving (§4.3) or order-agnostic (§4.4) alignment (Figure 3).



 Refer to caption 
Figure 3: The order-preserving and order-agnostic statement–sentence alignment framework for timeline-aware reranking (§4.3).


4.1 Chronological Document Representation



In an offline preprocessing step, we split each document into sentences and prompt an LLM to order them chronologically by the events they describe (Step 1 in Figure 3).55
              5
              
              
              
            The total cost of this step using GPT-5.2 was under $50. Only the ordering changes; the sentence text is untouched. The resulting sequence is stored and reused at ranking time, and since the step is query-independent, it runs once per document.66
              6
              
              
              
            Further detailed in Appendix B.4.






4.2 Statement–Sentence Compatibility



Given a timeline query  q=(q_{1},\dots,q_{m})  and a candidate document now represented as a temporally ordered sentence sequence  d=(s_{1},\dots,s_{n}) , we first compute a sentence-level similarity matrix between the query and the candidate document. For each query statement  q_{i}  and document sentence  s_{j} , we use a pretrained sentence-pair scoring algorithm (Wang et al., 2020; Chen et al., 2024) to assign a semantic compatibility score
 S_{ij}=\phi(q_{i},s_{j}), 
where  \phi  is the scoring function (a cross-encoder in our experiments) and  S\in\mathbb{R}^{m\times n}  (Step 2 in Figure 3). Intuitively,  S_{ij}  estimates how well document sentence  s_{j}  is semantically similar to query statement  q_{i} .




We next describe our order-preserving and order-agnostic alignment methods, which isolate the contribution of temporal constraints. Both methods operate over the same score matrix  S  and differ only in whether the selected statement–sentence matches must preserve the temporal progression specified by the query.






4.3 Order-Preserving Alignment



Given the score matrix  S , we search for the highest-scoring monotonic alignment between the query statements and the temporally ordered document sentences. Let  F(i,j)  denote the best alignment score between the query prefix  (q_{1},\dots,q_{i})  and the document prefix  (s_{1},\dots,s_{j}) . We use a dynamic-programming procedure inspired by classical sequence-alignment algorithms (Needleman and Wunsch, 1970; Smith and Waterman, 1981), adapted to a semi-global (ends-free) setting (Huang et al., 2006; Šošić and Šikić, 2017). This formulation fits our retrieval task because a relevant document may contain additional material before, after, or between the sentences that support the query timeline.




The recurrence considers three transitions:




	
 F(i,j)=\max\begin{cases}F(i-1,j-1)+S_{ij},\\
F(i-1,j)+g_{q},\\
F(i,j-1)+g_{s}.\end{cases} 	
	





The first transition matches query statement  q_{i}  with document sentence  s_{j} . The second leaves a query statement unmatched, while the third skips a document sentence. The gap penalties  g_{q}  and  g_{s}  control the cost of leaving query statements or document sentences unmatched, respectively. Since skipping a query statement indicates incomplete support, it is penalized. Document sentences, however, may be skipped without penalty, as documents often contain background or intervening content. We therefore set  g_{s}=0  and tune  g_{q}  on the development set (see §5). The final alignment score,  F(m,n) , is computed after processing the full document.




To further encourage full query coverage, we add an explicit coverage term. After computing  F(m,n) , we recover the corresponding alignment path  P  by backtracking from  (m,n) . The path  P  consists of match and gap transitions, and we let  |P_{q}|  denote the number of query statements that are matched to document sentences along this path. Coverage is computed as follows:




	
 \mathrm{cov}(q,d)=\frac{|P_{q}|}{m}. 	
	





The final ra
  - rev_ev_8afa4a4d5dea01fb759243a7 · wrk_c4a344690372a0bbb3b25367 · parsed_394a15ba0f32ef2fcc69499f [24000, 32000): nking score is:




	
 f(q,d)=\frac{F(m,n)}{m}+\alpha\cdot\mathrm{cov}(q,d), 	
	


where  \alpha  controls the contribution of query coverage. This score favors documents that both align well semantically and support a larger fraction of the query timeline in the correct order.77
              7
              
              
              
            We tune  \alpha  on the development set; Appendix E, Figures 9 and 10, illustrates the effect of different  g_{q}  and  \alpha  values on ranking performance. Examples of the resulting alignment paths, including cases with complete and partial query coverage, are provided in Appendix E Table 4).




After constructing the compatibility matrix, the order-preserving alignment runs in  O(mn)  time; further complexity details are provided in Appendix B.6.






4.4 Order-Agnostic Alignment



The order-agnostic (OA) condition computes a maximum-weight
partial one-to-one bipartite matching between query statements
and document sentences using the Hungarian algorithm
(Kuhn, 1955). This condition captures local semantic
compatibility without constraining the order of the matched
evidence.




To permit partial matching, we augment the document side of the
bipartite graph with  m  dummy nodes. Matching a query
statement to a real document sentence contributes  S_{ij} ,
whereas matching it to a dummy node contributes the query-gap
score  g_{q} . We tune  g_{q}  on the development set and use
the selected value for both OA and OP.




The two conditions use the same compatibility matrix,
partial one-to-one matching objective, query-gap score,
coverage reward, and final scoring function. They differ only
in their feasible alignments: OA permits matches in any
document order, whereas OP requires the matched document
sentences to preserve the order of the query statements.








5 Experiments



We evaluate using the widely adopted two-stage retrieval setting Khattab and Zaharia (2020). First-stage retrievers rank the full document collection for each timeline query, after which a second-stage reranker rescores the retrieved query–document pairs. We describe the experimental setup in §5.1 and present the results in §5.2.




5.1 Experimental Setup



Query formulation.



We evaluate several query formulations to test whether state-of-the-art semantic retrievers and rerankers can capture temporal constraints when these constraints are made more explicit. For models that support instructions, we evaluate both standard retrieval and reranking instruction configurations and temporally informed instructions that ask the model to account for the specified progression of events (prompts provided in Appendix B.3). Results are reported for our best effort instructions. For models without an instruction interface, we concatenate the query statements either directly (using a space delimiter) or with a temporal connective (e.g., “then”) inserted between consecutive statements.






Retrievers.



For first-stage retrieval, we evaluate several recent strong dense retrieval models, including E5-Large and E5-Large-Instruct (Wang et al., 2024a), BGE-M3 (Chen et al., 2024), and Qwen3-Embedding-0.6B (Zhang et al., 2025b). We also evaluate BM25 (Robertson and Zaragoza, 2009),88
                8
                
                
                
              https://github.com/deepset-ai/haystack as a lexical candidate which achieves the highest candidate recall among the evaluated retrievers and is therefore used as the first-stage retriever for all reranking experiments detailed next. For models whose context window cannot accommodate the full document, we use the segmentation and pooling strategy described in Appendix B.1.






Neural rerankers.



We evaluate several strong neural rerankers by rescoring the top 250 documents retrieved by BM25.99
                9
                
                
                
              We use this cutoff because BM25 achieves 100% Recall@ 250 . candidates returned by BM25. These include BGE-Reranker-v2-m3 (Chen et al., 2024), a multilingual cross-encoder; MiniLM-L-12-v2 (Wang et al., 2020), a lightweight cross-encoders trained on MS MARCO (Campos et al., 2016); and Qwen3-0.6B-Rerank (Zhang et al., 2025b). Each query–document pair is scored directly as a single input pair. For models whose context window cannot accommodate the full document, we use the segmentation and pooling strategy described in Appendix B.2.






Evaluation.



We evaluate model performance using standard information retrieval metrics Manning et al. (2008): MRR@ 10 , Recall@ k , and mAP@ k .
For end-to-end evaluation, we report Recall@ 10 , Recall@ 50 , mAP@ 10 , and mAP@ 50 . We use mAP rather than nDCG because our evaluation uses binary rather than graded relevance labels.







Model	
Ord.	
Conn.	
MRR@10	
mAP@10	
mAP@50	
R@10	
R@50	


Retrievers	


BGE-M3	
–	
 \times 	
0.28	
0.16	
0.17	
0.30	
0.54	


BGE-M3	
–	
 \checkmark 	
0.27	
0.15	
0.17	
0.27	
0.52	


E5-Large	
–	
 \times 	
0.48	
0.25	
0.27	
0.31	
0.53	


E5-Large	
–	
 \checkmark 	
0.36	
0.20	
0.22	
0.32	
0.49	


E5-Large-Inst	
 \times 	
–	
0.33	
0.17	
0.18	
0.26	
0.40	


E5-Large-Inst	
 \checkmark 	
–	
0.27	
0.15	
0.29	
0.28	
0.37	


Qwen3-Embed	
 \times 	
–	
0.48	
0.29	
0.31	
0.41	
0.65	


Qwen3-Embed	
 \checkmark 	
–	
0.46	
0.29	
0.30	
0.43	
0.60	


BM25	
–	
–	
0.48	
0.35	
0.38	
0.49	
0.77	


Rerankers	


Qwen3-Rerank	
 \times 	
–	
0.69	
0.45	
0.47	
0.59	
0.82	


Qwen3-Rerank	
 \checkmark 	
–	
0.65	
0.44	
0.46	
0.59	
0.79	


BGE-Reranker	
–	
 \times 	
0.49	
0.28	
0.30	
0.43	
0.69	


BGE-Reranker	
–	
 \checkmark 	
0.53	
0.33	
0.35	
0.47	
0.70	


BGE-Reranker (OA)	
–	
–	
0.46	
0.23	
0.25	
0.41	
0.62	


BGE-Reranker (OP)	
–	
–	
0.65	
0.45	
0.47	
0.60	
0.80	


MiniLM-L12	
–	
 \times 	
0.57	
0.32	
0.35	
0.48	
0.72	


MiniLM-L12	
–	
 \checkmark 	
0.53	
0.30	
0.32	
0.45	
0.68	


MiniLM-L12 (OA)	
–	
–	
0.55	
0.36	
0.38	
0.50	
0.77	


MiniLM-L12 (OP)	
–	
–	
0.70	
0.50	
0.52	
0.62	
0.83	




Table 1: 
Test-set results for the best-performing run of each model–configuration pair. In the Ord. column,  \checkmark  denotes instructions that explicitly require consideration of temporal event order, whereas  \times  denotes order-neutral instructions. In the Conn. column,  \checkmark  indicates that query statements are joined using temporal connecting words, whereas  \times  indicates that they are separated by spaces. “–” denotes that a configuration is not applicable. Standard rerankers score each query–document pair directly; OA and OP denote order-agnostic and order-preserving alignment, respectively. Bold indicates the best overall result.






Model	
ordering	
MRR@10	
mAP@10	
mAP@50	
R@10	
R@50	


MiniLM-L12	
Random	
0.50	
0.32	
0.34	
0.48	
0.71	


MiniLM-L12	
Original	
0.67	
0.48	
0.50	
0.60	
0.83	


MiniLM-L12	
Temporal	
0.70	
0.50	
0.52	
0.62	
0.83	


BGE-Reranker	
Random	
0.44	
0.29	
0.32	
0.43	
0.76	


BGE-Reranker	
Original	
0.62	
0.42	
0.43	
0.57	
0.78	


BGE-Reranker	
Temporal	
0.65	
0.45	
0.47	
0.60	
0.80	




Table 2: Results by document sentences order on the test set: original, temporal (ordering the document sentences by the temporal order of the events described in them), and random (as control). Hyperparameters were selected exclusively on the development set and fixed before test-set evaluation.






5.2 Results



Table 1 presents the main results. We organize the analysis around our two research questions.




RQ1: How effectively do semantic retrievers and rerankers capture temporal relations between query events?



Overall, the results indicate that standard retrieval and reranking models capture these constraints to a quite limited extent. In fact, among the first-stage retrievers, the purely lexical (order ignorant) BM25 achieves the strongest results, while beating all dense retrievers — despite their semantic encoding abilities.




Making temporal progression explicit through model instructions also does not produce consistent imp
  - rev_ev_4210c89de385285ac81f63ec · wrk_c4a344690372a0bbb3b25367 · parsed_394a15ba0f32ef2fcc69499f [32000, 40000): rovements. Instructions yield no gains for the E5 and Qwen3 embedding models, nor the Qwen3-Rerank. Similarly, joining query sentences with a temporal connecting word, show no to weak improvements. Thus, neither stronger semantic modeling nor explicitly instructing compatible models to consider temporal progression reliably addresses the task.






RQ2: Does preserving temporal order improve reranking performance?



The results provide clear evidence that it does. Order-preserving (OP) alignment (§4.3) substantially outperforms both standard reranking and its order-agnostic (OA) counterpart (§4.4). With MiniLM-L12, OP achieves an MRR@ 10  of 0.70 and an mAP@ 10  of 0.50, compared with 0.55 and 0.36 for OA. Similarly, with BGE-Reranker, OP significantly improves MRR@ 10  from 0.46 to 0.65 and mAP@ 10  from 0.23 to 0.45. MiniLM-L12 OP also provides the strongest results across all reported metrics, including a Recall@ 50  of 0.83. We confirm these results using paired query-level significance tests over the 50 test queries and compute 95% confidence intervals for the corresponding pairwise performance differences. OP significantly outperforms OA and all evaluated retriever and reranker models, with  p<0.005  in every comparison.




The OA–OP comparison more directly isolates the value of temporal structure as both approaches construct alignments from the same statement–sentence compatibility scores and only differ in the temporal constraint step. The substantial and consistent improvements obtained by OP show that query decomposition and local semantic matching alone are insufficient. In answer to RQ2, explicitly preserving the temporal progression specified by the query provides a strong additional ranking signal.






Effect of document sentence order.



The sentence-ordering experiment in Table 2 supports this interpretation. Randomizing document sentences substantially degrades performance for every sentence-pair scorer, while both the original textual order and the inferred temporal order consistently perform better. This confirms that OP is sensitive to event order and that its improvements do not arise from semantic matching alone.




Inferred temporal ordering produces small numerical improvements over the original sentence order on most metrics, but the differences are not statistically significant. This does not indicate that order is unimportant, since both meaningful orderings substantially outperform the randomized control. Rather, it suggests that ReliefWeb reports are generally written in an approximately temporal chronological manner, making their original sentence order a useful approximation of the underlying event timeline.










6 Conclusion



We studied full-document retrieval for timeline sensitive queries, asking (1) whether current retrieval and reranking models capture temporal progression, and (2) whether explicitly preserving event order provides a ranking signal beyond semantic compatibility. Using a novel focused evaluation collection that separates statement-level support from temporal consistency, we find that strong semantic models provide only limited gains, while explicitly instructing compatible models to consider temporal progression yields no improvement. In answer to our first question, existing models therefore appear to poorly capture temporal constraints. For our second question, a controlled comparison between otherwise equivalent alignment models shows that order-preserving alignment significantly outperforms both its order-agnostic counterpart and all evaluated retrievers and rerankers. The degradation caused by randomizing sentence order further confirms that meaningful internal event order contributes beyond local semantic matching. Overall, our findings establish temporal progression as a valuable but yet unaddressed ranking signal, thus motivating future development of generic retrieval and reranking models that would effectively address temporal modeling as well.






Limitations



This study is intentionally focused and uses a modest evaluation collection of 66 timeline queries, including 50 test queries. This reflects the high cost of evidence-backed temporal relevance assessment, which requires verifying multiple query statements and reconstructing their chronological relations within each document. Although paired significance tests indicate that the larger observed differences are robust, the collection provides limited statistical power for smaller effects and fine-grained subgroup analyses. We mitigate concerns about assessment reliability through repeated-assessment consistency checks, a category-pruning audit, and targeted human validation.




The benchmark is derived from ReliefWeb disaster documents, which provide public, real-world event narratives but represent only one domain.
Finally, our benchmark construction relies on LLM-assisted relevance assessment and chronological sentence ordering; although we use evidence validation and human assessment to improve reliability, errors in these steps may affect both labels and preprocessing.






References



Anand et al. (2012)
A. Anand, S. Bedathur, K. Berberich, and R. Schenkel

Index maintenance for time-travel text search.

In Proceedings of the 35th International ACM SIGIR Conference on Research and Development in Information Retrieval,

SIGIR ’12, New York, NY, USA, pp. 235–244.

External Links: ISBN 9781450314725,
Link,
Document

Cited by: §2.


Bird and Loper (2004)
S. Bird and E. Loper

NLTK: the natural language toolkit.

In Proceedings of the ACL Interactive Poster and Demonstration Sessions,

Barcelona, Spain, pp. 214–217.

External Links: Link

Cited by: §B.4.


Campos et al. (2016)
D. F. Campos, T. Nguyen, M. Rosenberg, X. Song, J. Gao, S. Tiwary, R. Majumder, L. Deng, and B. Mitra

MS marco: a human generated machine reading comprehension dataset.

ArXiv abs/1611.09268.

External Links: Link

Cited by: §5.1.


Campos et al. (2014)
R. Campos, G. Dias, A. M. Jorge, and A. Jatowt

Survey of temporal information retrieval and related applications.

ACM Comput. Surv. 47 (2).

External Links: ISSN 0360-0300,
Link,
Document

Cited by: §2.


Chen et al. (2024)
J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, and Z. Liu

M3-embedding: multi-linguality, multi-functionality, multi-granularity text embeddings through self-knowledge distillation.

In Findings of the Association for Computational Linguistics: ACL 2024,  L. Ku, A. Martins, and V. Srikumar (Eds.),

Bangkok, Thailand, pp. 2318–2335.

External Links: Link,
Document

Cited by: §4.2,
§5.1,
§5.1.


Chieu and Lee (2004)
H. L. Chieu and Y. K. Lee

Query based event extraction along a timeline.

In Proceedings of the 27th Annual International ACM SIGIR Conference on Research and Development in Information Retrieval,

SIGIR ’04, New York, NY, USA, pp. 425–432.

External Links: ISBN 1581138814,
Link,
Document

Cited by: §2.


Dagan et al. (2006)
I. Dagan, O. Glickman, and B. Magnini

The pascal recognising textual entailment challenge.

In Machine Learning Challenges. Evaluating Predictive Uncertainty, Visual Object Classification, and Recognising Tectual Entailment,  J. Quiñonero-Candela, I. Dagan, B. Magnini, and F. d’Alché-Buc (Eds.),

Berlin, Heidelberg, pp. 177–190.

External Links: ISBN 978-3-540-33428-6

Cited by: §3.1.


Eirew et al. (2025)
A. Eirew, K. Bar, and I. Dagan

Beyond pairwise: global zero-shot temporal graph generation.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,  C. Christodoulopoulos, T. Chakraborty, C. Rose, and V. Peng (Eds.),

Suzhou, China, pp. 31440–31458.

External Links: Link,
Document,
ISBN 979-8-89176-332-6

Cited by: §2,
§3.3.


Gupta et al. (2025)
V. Gupta, S. Bedathur, and A. De

Retrieving continuous-time event sequences using neural temporal point processes with learnable hashing.

ACM Trans. Intell. Syst. Technol. 16 (2).

External Links: ISSN 2157-6904,
Link,
Document

Cited by: §2.


Gupta et
  - rev_ev_e95f7c7016b82941091ec2c4 · wrk_fb01613a62bb2c34cc7b0636 · parsed_9456b8a5c86155c660c82408 [0, 8000): 
TOC-Bench: A Temporal Object Consistency Benchmark for Video Large Language Models



Junzhe Chen
††thanks: junzhec@tju.edu.cn
  
Siyuan Meng

  
Yuxi Chen

  
Man Zhao

  
Wenyao Gui

  
Xiaojie Guo
††thanks: xj.max.guo@gmail.com
Affiliation: Tianjin University



Abstract

    
Video large language models (Video-LLMs) have achieved remarkable progress in general video understanding, yet their ability to maintain temporal object consistency remains insufficiently explored. Existing benchmarks primarily focus on event recognition, action understanding, or coarse temporal reasoning, but rarely evaluate whether a model can consistently preserve the identity, state, and temporal continuity of the same object across occlusion, disappearance, reappearance, state transitions, and cross-object interactions. As a result, current evaluations may overestimate temporal reasoning ability while overlooking failures in object-centric temporal coherence.
To address this issue, we introduce TOC-Bench, a diagnostic benchmark specifically designed to evaluate temporal object consistency in Video-LLMs. TOC-Bench is explicitly object-track grounded, where each queried subject is associated with a per-frame object trajectory and structured temporal event timeline. To ensure that benchmark items depend on temporally ordered visual evidence rather than language priors, single-frame shortcuts, or unordered frame cues, we propose a three-layer temporal-necessity filtering protocol that removes 60.7% of candidate QA pairs and retains 17,900 temporally dependent items spanning 10 diagnostic dimensions. From this filtered pool, we further construct a human-verified benchmark containing 2,323 high-quality QA pairs over 1,951 videos.
Experiments on representative Video-LLMs show that temporal object consistency remains a major unsolved challenge. Current models exhibit substantial weaknesses in event counting, event ordering, identity-sensitive reasoning, and hallucination-aware verification, despite strong performance on general video understanding benchmarks. These findings suggest that temporal object consistency is a major bottleneck for current Video-LLMs, and TOC-Bench offers a focused platform for diagnosing and improving object-aware temporal reasoning. The resource is available at https://github.com/cjzcjz666/toc_bench.git.

  



1 Introduction



Video-LLMs have made rapid progress in video understanding, enabling models to answer questions, describe events, localize moments, and reason over long and complex video inputs. Early video-instruction models such as VideoChatGPT, Video-LLaVA, VideoChat, Video-LLaMA, and LLaVA-NeXT-Video established effective paradigms for video-language instruction tuning [27, 25, 21, 7, 57]. More recent multimodal systems further improve long-context video perception and general multimodal reasoning [36, 6, 39, 34, 2]. Meanwhile, video understanding benchmarks have expanded from short-video QA and activity understanding [47, 46, 52] to broad temporal reasoning, long-video comprehension, and shortcut-aware evaluation [22, 13, 11, 42, 8, 14]. These advances raise a finer-grained evaluation question: can Video-LLMs maintain object-level consistency?




We refer to this capability as temporal object consistency: the ability to maintain the identity, state, and persistence of the same object throughout a video. This capability is important for real-world video understanding, where objects may be hidden, leave the scene, reappear, or interact over time. For instance, distinguishing whether an object disappears because it is occluded or leaves the frame, identifying whether a reappearing object is the same instance, and determining whether one object’s state change happens before another object’s event all require temporally ordered evidence anchored to specific objects. Without this capability, a model may correctly recognize individual events but still fail to reason about object persistence and object-level temporal relations.




Despite its importance, temporal object consistency remains insufficiently evaluated as a dedicated evaluation axis. Existing benchmarks have substantially advanced broad temporal understanding, long-form reasoning, and comprehensive video evaluation, but they are often built from video-level annotations, captions, or human-written questions rather than explicit object tracks and event timelines. Recent shortcut-aware benchmarks further show that many video-language questions can be solved from static frames or question-answer text alone [8, 26, 18], but they mostly operate at the video-text, event, or temporal-concept level. This leaves an gap in Video-LLM evaluation: existing benchmarks do not directly test whether models can preserve object identity, state, and temporal relations through occlusion, disappearance, reappearance, and cross-object interactions.




To address this gap, we introduce TOC-Bench, a diagnostic benchmark for evaluating temporal object consistency in Video-LLMs. TOC-Bench is object-track grounded: each queried subject is anchored to an explicit per-frame object track, and each QA item is derived from structured object-event timelines rather than free-form object mentions. It contains 2,323 human-verified QA pairs over 1,951 real videos, covers 10 diagnostic dimensions in three difficulty tiers, and supports four deterministic task formats: four-way multiple choice, statement pair, numerical count, and event ordering. TOC-Bench further applies temporal-necessity filtering and includes hallucination-aware variants to reduce shortcut-solvable questions and test whether models over-assume nonexistent objects or events, complementing recent efforts to evaluate video-language hallucination [20, 40]. Representative examples across the supported task formats are shown in fig. 1.



 Refer to caption 
Figure 1: 
Representative TOC-Bench QA examples.
The benchmark supports multiple deterministic task formats, including four-way multiple choice, statement-pair judgment, event ordering, and numerical counting.
Correct answers are highlighted in green.



We evaluate 23 representative Video-LLMs on TOC-Bench and find that temporal object consistency remains a significant bottleneck. Current models remain far below human performance, especially on event counting, event ordering, identity-sensitive reasoning, and hallucination-aware verification. These findings suggest that strong general video understanding models do not yet imply reliable object-level temporal reasoning.




Our contributions are summarized as follows:





• 

We introduce temporal object consistency as a dedicated evaluation capability for Video-LLMs, distinct from event-level or video-level temporal reasoning. TOC-Bench evaluates this capability through 10 diagnostic dimensions in three difficulty tiers.




• 

We instantiate this axis as TOC-Bench, an object-track grounded diagnostic benchmark in which each queried subject is tied to a per-frame object track and each answer is derived from a structured object-event timeline. The benchmark contains 2,323 human-verified QA pairs over 1,951 videos and supports four deterministic task formats.




• 

We propose a shortcut-aware and hallucination-aware diagnostic protocol. Starting from 45,527 generated QA pairs, the temporal-necessity filter removes items answerable from text-only, single-frame, or shuffled-frame settings and retains 17,900 temporally dependent candidates. We further integrate hallucination-aware variants and report hallucination diagnostic accuracy (HDA) to evaluate object/event hallucination robustness.










2 Related Work



2.1 Video Large Language Models



Recent Video-LLMs extend VLMs to video understanding through video-specific instruction tuning, long-context modeling, and large-scale multimodal foundation models. Representative models such as VideoChatGPT [27], Video-LLaVA [25], VideoChat [21], VideoLLaMA 2 [7], LLaVA-NeXT-Video [57], and LLaVA-Video
  - rev_ev_72403e07af31dfe03003c043 · wrk_fb01613a62bb2c34cc7b0636 · parsed_9456b8a5c86155c660c82408 [8000, 16000):  [58] adapt image-language models to video QA, captioning, and dialogue. More recent models, including VideoChat-Flash [24], InternVideo2/2.5 [38, 39], Qwen2.5-VL [2], Qwen3-VL [1], InternVL3 [59], and Tarsier2 [53], further improve long-context perception and general multimodal reasoning. Despite these advances, many Video-LLMs still rely on frame sampling, visual-token compression, or global temporal aggregation, which can weaken the object-level continuity needed for temporal object consistency.






2.2 Video QA Benchmarks and Temporal Evaluation



Video QA benchmarks have evolved from short-video QA datasets such as MSVD-QA [46], MSRVTT-QA [47], ActivityNet-QA [52], TGIF-QA [16], NExT-QA [44], and STAR [41], to broader Video-LLM evaluation suites such as EgoSchema [28], MVBench [22], Video-MME [13], Video-MME-v2 [14], MMBench-Video [11], LongVideoBench [42], and LVBench [37]. These benchmarks cover activity understanding, long-form comprehension, multi-domain QA, and broad temporal reasoning, but most are built from video-level annotations, captions, or human-written questions rather than explicit object identity tracks.




Recent benchmarks have also examined whether Video-LLMs rely on shortcuts when answering temporal questions. TempCompass [26], TVBench [8], TemporalBench [4], and RTV-Bench [48] reduce reliance on static frames, text priors, or weak temporal supervision. Among them, VITATECS [23] is the closest to our work in its diagnostic motivation: it evaluates temporal concept understanding using counterfactual video-text descriptions. TOC-Bench differs by shifting the diagnostic unit from video-level temporal concepts to tracked object instances. Each queried subject in TOC-Bench is grounded in a per-frame object track, and each question is derived from object-specific event timelines rather than from video-text description pairs.






2.3 Object-Centric Video Grounding and Tracking



Object-centric video grounding has been advanced by segmentation, tracking, and referring video object segmentation methods such as Segment Anything [17], SAM2 [33], Track Anything [50], SAM2Long [10], and VideoRefer Suite [54]. These methods provide tools for localizing, segmenting, and following objects in videos. TOC-Bench uses them as infrastructure rather than as evaluation targets: the benchmark asks whether Video-LLMs can use object-track evidence to answer temporally grounded questions about the same object over time.








3 TOC-Bench: Temporal Object Consistency Benchmark



TOC-Bench evaluates temporal object consistency in Video-LLMs, focusing on whether models can track object identity, state, and persistence across time. We use diagnostic to mean that the benchmark isolates this capability through controlled, automatically gradable QA items rather than broad average-case video QA.




TOC-Bench contains 2,323 human-verified QA pairs from 1,951 unique videos across four public sources: Charades [35], Perception Test [31], OVIS [32], and MOSE [9]. The total video duration is 15 h 37 min, with an average length of 28.8 s. Questions are organized around object grounding (O), temporal evidence (T), and consistency constraints (C), forming three difficulty tiers: Tier 1 (O+T) for single-object temporal reasoning, Tier 2 (O+T+C) for cross-time consistency of one object, and Tier 3 (O+T+C \times 2) for consistency reasoning across two objects. Overall, TOC-Bench covers 10 diagnostic dimensions and four task formats, including multiple choice, statement pair, numerical count, and event ordering. These dimensions are not meant to cover all forms of video reasoning. Instead, they are designed to capture the core aspects of temporal object consistency, including object persistence, event timing, state change, repeated-event accumulation, identity preservation, relative spatial change, and cross-object temporal relations.




3.1 Benchmark Construction



TOC-Bench is built through a three-stage pipeline, as shown in fig. 2. Stage 1 derives object tracks and event timelines from source videos. Stage 2 converts these structured records into reasoning units and candidate QA pairs. Stage 3 applies temporal-necessity filtering and human verification to obtain the final benchmark.



 Refer to caption 
Figure 2: The construction pipeline of TOC-Bench.


Video curation and object-track annotation.



As shown in fig. 3, TOC-Bench starts from 16,321 candidate videos from four public datasets. Charades provides daily indoor activities with rich object interactions, while Perception Test contains scripted videos designed for physical, memory, and temporal reasoning. OVIS and MOSE contribute occlusion-heavy videos, which are useful for constructing reappearance, occlusion, and cross-object reasoning questions. Thus, although the QA items are newly constructed, the underlying object-level temporal phenomena occur in real videos rather than synthetic scenes.




For each video, we use Qwen3-VL-8B-Instruct [1] with up to 10 evenly sampled frames to propose distinct physical objects and people. The extracted noun phrases are used as prompts for SAM3 [5] to obtain candidate per-frame object tracks. We remove low-quality, fragmented, or visually ambiguous tracks, and derive temporal events such as appearance, disappearance, occlusion, reappearance, and cross-object relations from the retained tracks. Qwen3-VL-8B-Instruct and SAM3 are therefore used for scalable candidate annotation, while downstream QA construction relies on filtered object tracks and rule-derived event timelines. More details are provided in appendix A.



 Refer to caption 
Figure 3: Source video composition of TOC-Bench.




QA construction and generation.



The QA pairs are newly constructed from object tracks and event timelines rather than inherited from the source datasets. From the videos with extracted tracks and events, we sample 6,000 videos for QA construction, prioritizing valid object tracks, clear temporal events, and sufficient object-level changes. For each sampled video, we convert object tracks and event annotations into structured reasoning units. Each reasoning unit specifies the queried object, relevant event or state, diagnostic dimension, answer type, correct answer, and admissible distractors. This step produces 547,610 reasoning units.




We then convert reasoning units into question skeletons. A skeleton fixes the question structure, answer options, correct label, and task format before natural-language generation. From the reasoning units, we construct 45,527 skeletons covering 10 diagnostic dimensions and four task types. GPT-5.4-mini is used only for surface realization: it improves the wording of a pre-specified QA record, while object references, answer labels, temporal buckets, numerical answers, and ordering relations remain fixed by the skeleton. We also add hallucination-aware variants and distractors, including nonexistent subjects, nonexistent events, and plausible but visually unsupported options. Implementation details are provided in appendix B.






Filtering and verification.



After QA generation, we apply a three-layer temporal-necessity filter. The text-only filter removes items answerable from the question and options alone. The single-frame filter removes items answerable from individual frames. The frame-shuffled filter removes items whose answers do not depend on the original temporal order. These filters reduce the likelihood that retained questions can be solved from language priors, static visual cues, or unordered frame evidence. The filtering process retains 17,900 of 45,527 generated QA pairs as a candidate pool.




We further sample 3,000 filtered items for human verification. Annotators inspect the corresponding videos, questions, answer candidates, and ground-truth labels. Minor issues such as unclear wording, duplicated options, or slight reference ambiguity are manually revised when the intended evidence and answer remain valid. I
  - rev_ev_6e99153dfdc5d17e7dfc28f2 · wrk_fb01613a62bb2c34cc7b0636 · parsed_9456b8a5c86155c660c82408 [16000, 24000): tems are removed only when they have severe evidence or label problems, such as tracking errors, insufficient visual support, incorrect answers, or a clear mismatch between the QA item and the video. This process yields the final 2,323 human-verified QA pairs.




Upstream models are used only to improve scalable candidate construction and surface realization; final answers are fixed by structured object-event records and retained after rule-based checks and human verification. Additional details on filtering and model-dependence control are provided in appendices C and D.








3.2 Dataset Statistics



TOC-Bench prioritizes diagnostic validity and human verification over raw scale. From 45,527 generated QA pairs, the three-layer filter retains 17,900 temporally dependent candidates, from which we manually verify 2,323 QA pairs over 1,951 videos. Each video contributes 1.19 QA pairs on average, preventing a small number of videos from dominating the benchmark. Charades and Perception Test contribute most items, while MOSE and OVIS provide additional occlusion-heavy cases.



 Refer to caption 
Figure 4: 
Overall composition of TOC-Bench.
(a)-(d) depict the distribution of QA items across the 10 diagnostic dimensions, with colors indicating tier assignments; the question-format distribution; the tier-level composition; and the source-dataset distribution, respectively.



As shown in fig. 4, TOC-Bench covers 10 diagnostic dimensions, with temporal location, duration category, event count, and conditional state forming the largest groups. TOC-Bench intentionally uses deterministic formats rather than open-ended generation, because the goal is reproducible diagnosis of object-level temporal consistency rather than free-form response evaluation. It includes 1,355 multiple-choice questions, 563 statement-pair questions, 300 numerical questions, and 105 event-ordering questions. At the tier level, TOC-Bench contains 1,296 Tier-1 items, 562 Tier-2 items, and 465 Tier-3 items, so 44.2% of the dataset requires either cross-time consistency for the same object or consistency reasoning across two objects.



 Refer to caption 
Figure 5: 
Hallucination-aware composition of TOC-Bench in multiple-choice dimensions.
The stacked bars show the number of clean items, distractor-only items, nonexistent-subject variants (variant A), and nonexistent-event variants (variant B) in each dimension.



TOC-Bench includes hallucination-aware items to test whether models can reject plausible but visually unsupported objects or events. As shown in fig. 5, these items are concentrated in four multiple-choice dimensions: temporal location, duration category, relative spatial change, and conditional state. In addition to clean questions, the benchmark includes distractor-only items, nonexistent-subject variants (Variant A), and nonexistent-event variants (Variant B). This design tests whether a model can avoid inventing objects or events that are not supported by the video.




Table 1: 
Comparison between TOC-Bench and representative video understanding benchmarks.
TOC-Bench is designed as a diagnostic benchmark for temporal object consistency.
“Temporal filter” indicates whether the benchmark construction or evaluation explicitly controls text-only, single-frame, or frame-order shortcuts.



Benchmark	
Videos	
QA pairs	


Format
	
 


Object-track

grounded
	
 


Temporal

filter
	
 


Halluc.-

aware
	
 


Auto.

grading
	


MVBench	
4,000	
4,000	


MCQ
	
No	
No	
No	
Yes	


TVBench	
–	
2,654	


MCQ
	
No	
Yes	
No	
Yes	


EgoSchema	
5,000+	
5,000+	


MCQ
	
No	
Partial	
No	
Yes	


VITATECS	
–	
–	


Text-video matching
	
No	
Yes	
No	
Yes	


Video-MME	
900	
2,700	


MCQ
	
No	
No	
No	
Yes	


Video-MME-v2	
800	
3,200	





MCQ(8-option)

	
No	
Partial	
Partial	
Yes	


LongVideoBench	
3,763	
6,678	


MCQ
	
No	
Partial	
No	
Yes	


TOC-Bench	
1,951	
2,323	





MCQ/SP/Num/Ord

	
Yes	
Yes	
Yes	
Yes	




As shown in table 1, TOC-Bench is complementary to existing video understanding benchmarks. Existing benchmarks typically emphasize broad temporal reasoning, long-form understanding, temporal concept discrimination, or multi-domain video QA. TOC-Bench instead focuses on temporal object consistency and differs by combining object-track grounded subjects, temporal-necessity filtering, and hallucination-aware variants. Its contribution therefore lies in the evaluation design: converting real videos into object-track grounded, shortcut-controlled, and hallucination-aware diagnostic QA items. Since TOC-Bench evaluates this capability through deterministic QA rather than direct inspection of model internals, its results should be interpreted as behavioral evidence of whether object-level temporal evidence is available to the model. Additional dataset analysis is provided in appendix E.








4 Experiments



4.1 Evaluation Setup



We evaluate 23 prominent models on TOC-Bench, covering closed-source multimodal systems, open-source standard Video-LLMs, and open-source thinking or reasoning-style variants. Models are evaluated under a controlled frame-based protocol, with the exact number of sampled frames reported in table 2; most models use 32 uniformly sampled frames, while several legacy or model-specific baselines follow their feasible input settings. This protocol provides a reproducible visual evidence budget and reduces the influence of hidden API-specific video decoding or internal frame-selection strategies. Additional protocol details are provided in appendix F.




For closed-source models, we conduct evaluations via official APIs. For open-source models, all experiments are performed using two A800 GPUs with 80GB memory each. Human verification is used only to filter ambiguous or incorrectly labeled items during benchmark construction, while the human baseline is collected separately on the finalized QA items using only the video and question, without access to object tracks or construction metadata.




We use deterministic scoring for all task formats. Multiple-choice and statement-pair questions are scored by exact label match; numerical questions are normalized to the controlled answer set; and ordering questions require an exact order match.
Beyond overall accuracy and per-dimension accuracy across the 10 diagnostic dimensions, we report hallucination diagnostic accuracy (HDA) on hallucination-aware variants. Let  \mathcal{H}_{A}  and  \mathcal{H}_{B}  denote the nonexistent-subject and nonexistent-event subsets, respectively:




	
 \mathrm{HDA}=\frac{\sum_{q\in\mathcal{H}_{A}\cup\mathcal{H}_{B}}\mathbf{1}[\hat{a}_{q}=a_{q}]}{|\mathcal{H}_{A}\cup\mathcal{H}_{B}|}, 	
	
(1)	


where  \hat{a}_{q}  and  a_{q}  are the model prediction and ground-truth answer for question  q , and  \mathbf{1}[\cdot]  is the indicator function. A higher HDA indicates better rejection of plausible but visually unsupported objects or events.






4.2 Main Results



Table 2: 
Main evaluation results on TOC-Bench.
All values are percentages.
Frames denotes the number of sampled frames used as input.
Random denotes the expected accuracy of uniform guessing within the valid answer space of each item.
Exist = event existence, Count = event count, ReID = reappearance identity, R/D = reappearance / disappearance, X-Order = cross-object order, Order = event ordering, T-Loc = temporal location, Dur = duration category, Cond = conditional state, and Move = relative spatial change.
HDA denotes hallucination diagnostic accuracy, defined in eq. 1.




Model	
Frames	
Overall	
Exist	
Count	
ReID	
R/D	
X-Order	
Order	
T-Loc	
Dur	
Cond	
Move	
HDA	


Human	
-	
89.3	
94.5	
84.0	
100.0	
75.4	
87.2	
80.0	
94.5	
89.7	
91.4	
87.6	
89.5	


Random	
-	
30.4	
50.0	
25.0	
50.0	
50.0	
50.0	
10.4	
25.0	
25.0	
25.0	
25.0	
25.0	


Closed-source models	


GPT-5.5 [30]	
32	
47.1	
68.9	
18.3	
91.3	
78.4	
63.1	
24.8	
48.6	
44.6	
41.7	
43.8	
42.8	


Kimi-K2.6 [29]	
32	
45.0	
56.6	
19.3	
87.0	
69.4	
63.6	
22.9	
47.4	
30.1	
56.5	
43.
  - rev_ev_3e358b91952775f17eae0b47 · wrk_fb01613a62bb2c34cc7b0636 · parsed_9456b8a5c86155c660c82408 [24000, 32000): 8	
52.9	


Gemini-3.1-Pro-Preview [15]	
32	
43.9	
56.2	
18.7	
87.0	
67.2	
57.2	
17.1	
45.0	
40.1	
50.0	
43.8	
47.7	


Grok-4.3 [43]	
32	
43.8	
48.9	
19.7	
95.7	
70.9	
61.0	
17.1	
42.9	
39.7	
51.8	
46.6	
53.8	


Seed-2.0-Lite [3]	
32	
42.0	
57.5	
24.3	
95.7	
49.3	
52.9	
21.9	
40.9	
43.9	
43.5	
38.2	
41.2	


GLM-5V-Turbo [55]	
32	
37.9	
52.1	
13.7	
60.9	
67.9	
56.1	
17.1	
34.8	
42.3	
36.7	
33.1	
34.7	


Gemini-3.1-Flash-Lite-Preview	
32	
33.8	
37.9	
6.0	
91.3	
58.2	
48.1	
16.2	
38.0	
30.1	
39.6	
28.7	
41.2	


GPT-5.4-mini	
32	
33.1	
46.1	
21.3	
69.6	
47.8	
49.2	
11.4	
34.1	
21.8	
36.3	
28.7	
28.4	


Mimo-V2-Omni [45]	
32	
31.6	
47.5	
4.7	
69.6	
57.5	
47.6	
7.6	
30.3	
26.9	
42.1	
27.0	
35.1	


Open-source thinking / reasoning models	


Qwen3-VL-8B-Thinking [1]	
32	
32.1	
35.6	
14.0	
100.0	
35.1	
50.8	
10.5	
34.9	
24.7	
40.6	
30.3	
43.8	


VideoChat-R1.5-7B [49]	
32	
29.4	
45.2	
7.0	
100.0	
47.0	
47.1	
9.5	
29.3	
17.0	
40.6	
23.6	
33.1	


Video-R1-7B [12]	
32	
25.1	
34.2	
0.0	
100.0	
32.8	
46.5	
14.3	
25.6	
15.1	
35.3	
24.7	
32.5	


Open-source standard models	


Qwen2.5-VL-72B [2]	
32	
34.0	
47.5	
3.0	
95.7	
49.3	
50.3	
15.2	
38.2	
30.1	
40.6	
27.0	
42.6	


InternVL3-8B [59]	
32	
30.1	
42.5	
18.7	
91.3	
42.5	
43.3	
5.7	
32.0	
20.2	
31.7	
26.4	
27.8	


LLaVA-Video-72B [58]	
32	
28.9	
49.3	
15.0	
26.1	
47.0	
45.5	
14.3	
25.9	
21.5	
31.7	
24.2	
24.5	


VideoLLaMA3-7B [56]	
32	
28.4	
36.1	
33.7	
78.3	
30.6	
46.0	
16.2	
26.4	
17.0	
22.3	
27.0	
24.7	


LLaVA-Video-7B	
8	
27.9	
32.0	
26.3	
100.0	
31.3	
49.2	
9.5	
28.6	
21.5	
18.0	
27.0	
21.7	


Video-LLaVA-7B [25]	
8	
27.6	
51.1	
4.7	
8.7	
59.7	
47.1	
3.8	
25.6	
23.7	
28.4	
21.3	
25.6	


MiniCPM-V-2.6 [51]	
32	
27.1	
35.6	
18.7	
100.0	
44.0	
52.4	
9.5	
23.5	
17.0	
25.2	
24.7	
22.3	


Qwen2.5-VL-7B	
32	
27.0	
40.6	
0.7	
95.7	
38.8	
43.3	
14.3	
25.9	
15.1	
43.9	
25.8	
35.3	


LLaVA-OV-7B-1Frame [19]	
1	
25.4	
25.1	
28.3	
87.0	
36.6	
42.8	
9.5	
25.7	
17.9	
15.8	
23.0	
27.8	


Qwen3-VL-8B	
32	
25.2	
35.6	
12.3	
95.7	
41.8	
44.9	
11.4	
20.1	
17.6	
31.3	
20.2	
25.4	


Video-ChatGPT-7B [27]	
100	
21.0	
33.3	
30.7	
0.0	
47.8	
1.1	
7.6	
18.1	
19.6	
20.5	
14.0	
12.4	






TOC-Bench reveals a large human–model gap.



As shown in table 2 and fig. 6, human annotators achieve 89.3% overall accuracy, while the best-performing model, GPT-5.5, reaches 47.1%. Kimi-K2.6, Gemini-3.1-Pro-Preview, and Grok-4.3 follow with 45.0%, 43.9%, and 43.8%, respectively. This large gap suggests that TOC-Bench goes beyond surface-level video recognition and exposes failures in maintaining object identity, state, and temporal relations over time.



 Refer to caption 
Figure 6: 
Radar visualization of model performance across the 10 diagnostic dimensions of TOC-Bench.
The left plot compares human performance with representative closed-source models, while the right plot compares representative open-source models.
The visualization highlights the human–model gap and shows that event counting and event ordering remain difficult across model families.





Closed-source models lead, but temporal object consistency remains unsolved.



Closed-source models achieve the strongest overall results, averaging 39.8% accuracy. The best open-source standard model, Qwen2.5-VL-72B, reaches 34.0%, while the best open-source thinking model, Qwen3-VL-8B-Thinking, reaches 32.1%. Model scale and proprietary training improve performance, but the gap to human accuracy remains large, supporting our main claim that temporal object consistency is not well captured by existing Video-LLMs. Since Qwen3-VL-8B-Instruct is used as the filtering model, the retained set may be relatively harder for Qwen-style models under shortcut settings; we discuss this dependence in section D.1.






Thinking-style models help selectively but are not a complete solution.



Thinking or reasoning-style variants do not consistently outperform standard models. Qwen3-VL-8B-Thinking improves over Qwen3-VL-8B in both overall accuracy and HDA, but VideoChat-R1.5-7B and Video-R1-7B remain below several standard models. This suggests that reasoning-style inference can help in some cases, but it cannot fully compensate for missing object-level temporal evidence. When the visual representation does not reliably preserve object identity, repeated events, or frame-order information, longer reasoning traces alone are insufficient to solve temporal object consistency.






Event counting, ordering, and hallucination verification are key failure modes.



Models struggle most with structured temporal accumulation and chronological reconstruction. For example, GPT-5.5 reaches 68.9% on event existence and 78.4% on reappearance/disappearance, but only 18.3% on event counting and 24.8% on event ordering. HDA further reveals a distinct robustness axis: GPT-5.5 has the best overall score, while Grok-4.3 and Kimi-K2.6 achieve higher HDA scores. Thus, a model may answer ordinary temporal questions correctly while still over-assuming plausible but unsupported objects or events.






Implications for model design.



The failure patterns in TOC-Bench suggest that temporal object consistency is not solved by stronger language reasoning alone. Many Video-LLMs represent videos through sparse frame sampling, visual-token compression, or global temporal aggregation. These mechanisms are effective for coarse event recognition, but can discard the frame-level continuity needed to count repeated object events, distinguish occlusion from leaving the frame, and maintain identity across reappearance. In addition, much video-instruction data is organized around captions, general QA, or video-level events rather than object-track grounded supervision. This may explain why reasoning-style models improve some metrics but do not close the gap: if object-level temporal evidence is not preserved in the visual representation, longer reasoning traces cannot reliably recover it. Future models may benefit from object-centric memory, tracking-aware visual tokens, explicit visibility and event supervision, and training objectives that model object identity, event timestamps, and cross-object temporal relations.




Additional evaluation breakdowns, including tier-level accuracy, format-level accuracy, hallucination-bucket results, and model-by-dimension visualizations, are provided in appendix G.










5 Conclusion



We introduce TOC-Bench, a diagnostic benchmark for evaluating temporal object consistency in Video-LLMs. By grounding questions in object tracks and event timelines, TOC-Bench tests whether models can maintain object identity, state, and persistence across occlusion, reappearance, and cross-object interactions. It further combines temporal-necessity filtering with hallucination-aware variants to reduce shortcut-solvable questions and probe unsupported object/event assumptions.
Experiments show that current Video-LLMs remain far below human performance, especially on event counting, event ordering, identity-sensitive reasoning, and hallucination-aware verification. This suggests that strong general video understanding does not yet imply reliable object-level temporal reasoning. The current verified set prioritizes diagnostic quality over scale; future work can expand TOC-Bench with larger evaluation and training splits, and use this object-track grounded paradigm to train models with stronger object-centric memory and temporally grounded reasoning.








References



[1]
S. Bai, Y. Cai, R. Chen, K. Chen, X. Chen, Z. Cheng, L. Deng, W. Ding, C. Gao, C. Ge, et al. (2025)

Qwen3-vl technical report.

arXiv preprint arXiv:2511.21631.

Cited by: §2.1,
§3.1,
Table 2.


[2]
S. Bai, K. Chen, X. Liu, J. Wang, W. Ge, S. Song, K. Dang, P. Wang, S. Wang, J. Tang, H. Zhong, Y. Zhu, M. Yang, Z. Li, J. Wan, P. Wang, W. Ding, Z. Fu, Y. Xu, J. Ye, X. Zhang, T. Xie, Z. Cheng, H. Zhang, Z. Yang, H. Xu, and J. Lin (2025)

Qwen2.5-vl technical report.

arXiv preprint arXiv:2502.13923.

Cited by: §1,
§2.1,
Table 2.


[3]
ByteDance S
  - rev_ev_76f2bb0479e3ad96ea271428 · wrk_2093f23924d40f98dbd0f589 · parsed_753231a9a27f1c4d86f1a165 [0, 8000): 
HiMu: Hierarchical Multimodal Frame Selection

for Long Video Question Answering



Dan Ben-Ami

Affiliation: INSIGHT Lab, Ben-Gurion University of the Negev, Israel

  
Gabriele Serussi

Affiliation: INSIGHT Lab, Ben-Gurion University of the Negev, Israel

  
Kobi Cohen

Affiliation: Ben-Gurion University of the Negev, Israel

  
Chaim Baskin

Affiliation: INSIGHT Lab, Ben-Gurion University of the Negev, Israel

Affiliation: Data Science Research Center, Ben-Gurion University of the Negev, Israel



Abstract

    
Long-form video question answering requires reasoning over extended temporal contexts, making frame selection a critical bottleneck for multi-modal large language models (MLLMs) bound by finite context windows. Within the controlled frame-budget regime that governs practical deployment, prior selectors score frames against a single global query embedding; as a result, compositional multimodal questions that involve temporal ordering or cross-modal cues such as “what happens on screen right after the narrator mentions the reaction?” are flattened into a representation that loses sub-event ordering and modality bindings. We introduce HiMu, a training-free framework for compositional multimodal frame selection. A single text-only LLM call decomposes the query into a hierarchical logic tree whose leaves are atomic predicates, each routed to a lightweight expert spanning vision (CLIP, open-vocabulary detection, OCR) and audio (speech recognition and non-speech sound matching). Expert signals are normalized, smoothed to align across modalities, and composed bottom-up through fuzzy-logic operators that enforce temporal sequencing and adjacency, yielding a continuous per-frame satisfaction curve. Under the standard 16-frame budget on Video-MME, LongVideoBench, and HERBench-Lite, HiMu achieves state-of-the-art accuracy among frame selection methods and improves over uniform sampling across seven diverse MLLMs as a drop-in module, matching the accuracy of uniform sampling at  4\times  its frame budget, without retraining and without multiple iterative MLLM calls during selection. Project page:  [Uncaptioned image] 

  









 [Uncaptioned image] 


\@makecaption
Figure 1HiMu: compositional, multimodal frame selection under a controlled frame budget.
Left: flat similarity selectors collapse multimodal, compositional queries into a single embedding and retrieve query-irrelevant frames; HiMu instead parses the query into a logic tree whose leaves (ASR, CLIP, …) are scored by modality-specific experts and composed into a per-frame satisfaction curve  T(t) .
Right: on Video-MME, HiMu Pareto-dominates prior controlled selectors (AKS, VSLS, BOLT, T∗, MDP3) and uniform sampling across frame budgets, matching uniform-at- K{=}64  with only  K{=}16  frames.




1 Introduction



Long-form video question answering (VideoQA) requires reasoning over extended temporal horizons. Due to the finite context windows of current MLLMs [2, 6, 23], processing entire videos at native frame rates is computationally infeasible. Practical systems must therefore operate within a controlled frame budget: a small, fixed set of frames passed to the MLLM. Within this regime, frame selection, a form of visual token reduction [16], becomes a critical bottleneck: regardless of its expressiveness, a model can answer correctly only when given the relevant visual evidence.




The dominant family of controlled frame selectors scores each candidate frame against the query through a frozen vision-language encoder and keeps the top- K  [24, 39, 20, 27, 26]. While computationally lightweight, these methods collapse long, compositional queries into a single dense vector, forcing distinct temporal and semantic constraints to be evaluated through one global similarity score. Consider “After the narrator mentions the chemical reaction, what happens to the beaker on the left?”: answering it requires reasoning jointly over audio (the narration) and vision (the beaker’s state) and enforcing their temporal order, but a vision-only encoder is blind to audio and a global similarity score cannot enforce sub-event ordering. A second line of work injects explicit relational operators into selection [36, 13], using compact, task-specific relation vocabularies or dense per-frame grounding. Multi-call methods that repeatedly invoke an MLLM within the selection loop [9, 30, 5, 18, 37] reason more richly but sit in a different compute class (Table 1).




What is missing is a selector that is at once modality-complete and compositional, yet stays within the controlled frame-budget cost.
We introduce HiMu (Hierarchical Multimodal Frame Selection), a training-free framework that resolves compositional and multimodal structure within the controlled frame-budget setting, without any MLLM call during selection. The core insight is that complex natural-language queries naturally decompose into structured logic trees. HiMu uses a single text-only LLM call to parse the query into a hierarchical tree of atomic predicates; each leaf is routed to a lightweight modality-specific expert spanning visual experts (CLIP, open-vocabulary detection (OVD), and OCR) and audio experts (automatic speech recognition (ASR) and contrastive language-audio pretraining (CLAP)). The localized signals are evaluated over the timeline and composed bottom-up through continuous fuzzy-logic operators, yielding a per-frame satisfaction curve  T(t)\in[0,1]  from which the final frames are sampled. Because the lone LLM call sees only the text query, HiMu avoids the thousands of visual tokens that dominate every MLLM-based selector, keeping per-query cost within the latency class of competing controlled selectors.




Across Video-MME [11], LongVideoBench [32], and HERBench-Lite [3], HiMu achieves state-of-the-art accuracy among controlled frame selection methods. As a plug-and-play module, it consistently improves over uniform sampling for seven diverse MLLMs, ranging from open-source 8B models to proprietary frontier models, without any model-specific tuning. These gains are strongest on longer videos, indicating that query-aware evidence selection can recover relevant context more efficiently than simply increasing uniform coverage.




Our contributions can be summarized as follows:


• 

A compositional framework for query-aware frame selection that decomposes queries into hierarchical logic trees, routes atomic predicates to modality-specific experts, and is the first controlled frame selector to treat audio (ASR and CLAP) as first-class evidence, composing their signals via fuzzy-logic operators enforcing temporal sequencing and adjacency.




• 

A training-free, single-shot pipeline that replaces iterative MLLM inference with one text-only LLM planning step and selectively reused lightweight expert evidence, keeping per-query latency within the class of competing controlled selectors and avoiding MLLM calls during selection.




• 

State-of-the-art accuracy among controlled frame selectors on Video-MME [11], LongVideoBench [32], and HERBench-Lite [3], with plug-and-play gains across seven MLLMs and consistent advantages across frame budgets, providing evidence that compositional query representation, not larger context alone, is the missing ingredient.










2 Related Work



Table 1: Comparison of frame selection methods for long-form video QA.
Latency columns report selector-side first-query and cached per-query cost for
a 10-minute video (600 frames at 1 FPS,  K{=}16 ), one query, on
8 \times  NVIDIA RTX 6000 Pro GPUs, excluding the final QA call.
HiMu latencies are measured; all others are estimates from reported
numbers normalized to this protocol, and are order-of-magnitude.
Gray rows denote agentic/multi-call methods shown for latency reference only.



 


Method (Venue)
	
 


Train-

Free
	
 


Query

Representation
	
 


Selection

Evidence
	
 


First-query

latency (s)
	
 


Per-query

latency (s)
	
 


Interpretabil
  - rev_ev_b7799bc6de018dbc9a5b6599 · wrk_2093f23924d40f98dbd0f589 · parsed_753231a9a27f1c4d86f1a165 [8000, 16000): ity

(Compositional Qs)
	


FFS (CVPR’25)	
✗	
Learned policy	
Vis.	
0.4	
0.2	
None	


VidF4 (NLPCC’25)	
✗	
Learned score fn.	
Vis.	
1.0	
0.3	
None	


BOLT (CVPR’25)	
✓	
Global embedding	
Vis.	
1.2	
0.1	
Per-frame score	


AKS (CVPR’25)	
✓	
Global embedding	
Vis.	
2.0	
0.2	
Per-frame score	


MDP3 (ICCV’25)	
✓	
Global embedding	
Vis.	
2.0	
0.2	
Per-frame score	


T∗ (CVPR’25)	
✓	
Flat object queries	
Vis. (OVD)	
7.5	
7.5	
Detection logs	


VSLS (NeurIPS’25)	
✓	
Fixed relation triplets	
Vis. (OVD)	
8.0	
7.0	
Detection logs	


HiMu (ours)	
✓	
Hierarchical logic tree	
Vis.+Aud.	
4.6	
1.9	
Frame \times Expert scores	


Agentic / multi-call methods shown for latency reference only; not part of the controlled frame-budget comparison	


VideoZoomer (ICLR’26) [8]	
✗	
Implicit (iterative VLM)	
Vis.	
15	
13	
None	


LVAgent (ICCV’25) [5]	
✗	
Implicit (multi-agent MLLM)	
Vis.	
34	
30	
None	


VCA (ICCV’25) [35]	
✓	
Implicit (iterative VLM)	
Vis.	
 {\sim} 60	
 {\sim} 55	
None	






Controlled frame selection methods for long-video QA aim to identify informative frames within a fixed budget, without invoking the downstream MLLM during selection. Table 1 compares these methods with HiMu, which represents the query as an explicit logic tree over both visual and audio evidence.




Similarity-based frame selection.



The most efficient selectors score each frame against the query through a frozen vision-language encoder.
BOLT [20] pairs query-frame similarity (e.g., CLIP  [24]/ SigLIP [39]) with inverse-transform sampling to prioritize relevant frames while preserving selection diversity; AKS [27] recursively splits the timeline, allocating more keyframes to high-scoring segments; and MDP3 [26] formulates selection as a determinantal point process solved via dynamic programming, capturing relevance, diversity, and sequentiality.
These methods add minimal overhead, yet they collapse multi-clause queries into a single dense representation, offering limited capacity to preserve sub-event ordering or cross-modal bindings that a query may demand (e.g. distinguishing a spoken reference from a visual action and enforcing their temporal adjacency).
Learning-based variants (e.g. Frame-Voyager [38], FFS [4], MLLM-FS [14], VidF4 [17]) train scoring or policy modules for richer signals, but require task-specific supervision.
Most selectors in this family compute scores from visual-only features; audio, when available, is typically consumed downstream rather than used to drive selection.






Structured and logic-based selection.



A second line of work injects explicit relational or logical operators into selection.
T* [36] (detector-based variant) casts temporal search as spatial search, using YOLO-World [7] in an iterative loop that samples frames, detects objects, and reweights the distribution toward relevant evidence.
VSLS [13] extends this idea with four predefined dependencies (spatial co-occurrence, temporal proximity, attribute dependency, causal order), using relation checks to iteratively refine the sampling distribution.
These methods establish that explicit relational structure aids selection, though over flat queries grounded by a single detector family and refined by repeated query-conditioned passes. HiMu extends this to nested composition over heterogeneous visual and audio experts.
HiMu instead parses the query once into a hierarchical tree and composes cached or query-conditioned expert signals in a non-iterative selection pass, avoiding MLLM calls during selection.






Agentic and multi-call VideoQA systems.



A separate family of VideoQA systems trades compute for deeper reasoning by repeatedly invoking an MLLM or VLM inside the selection loop, either through agent planners that call tools iteratively [9, 30, 5, 18, 31, 8, 35] or MLLM-in-the-loop scorers [37, 40]. These systems address the broader task of finding answer-relevant evidence in long videos, but their iterative visual-language inference places them in a different compute regime from controlled frame selectors; we therefore include representative methods in Table 1 only as latency references, not as directly comparable selector baselines.



 Refer to caption 
Figure 2: The HiMu pipeline. (1) An LLM parses the question into a logic tree of modality-specific experts. (2) Experts (CLIP, ASR, OVD, CLAP) extract raw signals, which are then normalized and smoothed. (3) Fuzzy logic operators compose signals into a temporal satisfaction curve. (4) Top frames are sampled for the MLLM using PASS.






3 Method



We decode the video at a fixed rate (e.g. 1 fps) into  \mathcal{V}=\{v_{1},\dots,v_{N}\} , where  v_{t}  is the RGB frame at timestep  t  and  a_{t}  the audio window centred on it, so every expert signal in Sec. 3.3 shares the index  t\in\{1,\dots,N\} . Given  \mathcal{V}  with its aligned audio, a natural-language question  Q  (optionally with answer options), and a frame budget  K\ll N , HiMu selects the  K  most question-relevant frames for a single downstream MLLM call.
The pipeline (Fig. 2) proceeds in four stages: (i) a text-only LLM decomposes  Q  into a hierarchical logic tree  \mathcal{T}  (Sec. 3.1); (ii) each leaf is scored by a modality-specific expert, and the resulting signals are lightly post-processed (Sec. 3.2); (iii) signals are composed bottom-up via fuzzy-logic operators into a per-frame satisfaction curve; and (iv) the top- K  frames are selected via PASS (Sec. 3.3). Thus, the only LLM interaction inside selection is a text-only tree parsing call; expert scoring then proceeds from cached features or from query-conditioned detector (OVD) when the tree requires it.




3.1 Hierarchical Query Decomposition



A single text-only LLM call receives  Q  (with answer options, if multiple-choice) and outputs a hierarchical logic tree  \mathcal{T}  in structured JSON. The tree generation is a text-in, text-out forward pass. The exact system prompt and the JSON schema constraint are provided in Appendix A. The tree has two node types:




Leaf nodes.



Each leaf specifies a modality-specific expert and a text query:  \ell=(\texttt{expert},\,\texttt{query}) , where  \texttt{expert}\in\{\textsc{clip},\textsc{ovd},\textsc{ocr},\textsc{asr},\textsc{clap}\}  and query is a natural-language atomic predicate (e.g. ovd(‘‘red car’’) or asr(‘‘reaction’’)). The LLM routes each predicate to the best-suited expert: actions, scenes, and abstract visual concepts  \to  clip; physical objects and people  \to  ovd; on-screen text  \to  ocr; spoken content  \to  asr; environmental sounds  \to  clap. Routing rules and worked examples are in the system prompt.






Internal nodes.



Each internal node applies one of four logical or temporal operators to its children:


• 

And: co-occurrence; all children must be active simultaneously.




• 

Or: disjunction; at least one child must be active.




• 

Seq: temporal sequence; children are ordered chronologically.




• 

RightAfter: tight temporal adjacency; the effect immediately follows the cause.










MCQ tree pattern.



For MCQs, the tree factors shared context from answer-specific branches, typically following the And(shared_context, Or(option_1, ..., option_n)) pattern. Each option branch decomposes into expert-specific predicates (Fig. 3).








3.2 Multimodal Expert Signals Extraction and Processing



Leaf nodes are grouped by expert type for efficient batched inference. Each expert produces a per-frame raw relevance signal  u_{i}(t)\in\mathbb{R}  for leaf  i  at every timestamp  t\in\{1,\dots,N\} . Five experts span two modality categories; to our knowledge, no prior frame selector leverages audio experts, and we show their inclusion is critical for key-moment discovery.




Visual experts.
CLIP [24] computes cosine similarity between frame and text-query embeddings, mapped to  [0,1] ; frame embeddings are extracted once and shared across all clip leaves.
OVD [7] runs open-vocabulary object detection, returning the maximum det
  - rev_ev_5d1b15adbc8c215e65f02c50 · wrk_2093f23924d40f98dbd0f589 · parsed_753231a9a27f1c4d86f1a165 [16000, 24000): ection confidence for the queried class per frame; query variations (singular/plural, with/without adjectives) are generated for robust matching.
OCR [22] performs on-screen text recognition with substring and Levenshtein-distance fuzzy matching.




Audio experts.
ASR [25] transcribes the audio track once into timestamped word segments; queries are matched via exact substring matching (score  =1.0 ) or, failing that, semantic similarity via a sentence-embedding model, with segment scores mapped to frames by temporal-overlap weighting.
CLAP [33] computes cosine similarity between frame-aligned audio chunks and the text query for non-speech sounds (environmental sounds, effects, music).




Caching and conditional execution.
CLIP, ASR, CLAP, and OCR features are query-independent and cached per video, following index-scale video retrieval [28]; only OVD is query-conditioned and re-run per query. Unused experts are skipped entirely.




Normalization.



Raw expert scores live on incomparable scales (CLIP cosine similarities, OVD confidences, binary ASR matches), each with different ranges and noise profiles. Each signal  u_{i}  is mapped to  (0,1)  via:




	
 \tilde{u}_{i}(t)\;=\;\sigma\!\left(\gamma\cdot\frac{u_{i}(t)-\mathrm{med}(u_{i})}{\mathrm{MAD}(u_{i})+\delta}\right), 	
	
(1)	


where  \mathrm{med}(\cdot)  and  \mathrm{MAD}(\cdot)  denote the median and Median Absolute Deviation,  \sigma(\cdot)  is the sigmoid,  \gamma  controls sharpness, and  \delta  is a small stabilizer. Median/MAD gives robustness to the heavy-tailed distributions typical of detection and retrieval models, and the sigmoid yields a smooth, fuzzy-logic-compatible mapping. When multiple leaves share an expert, statistics are computed jointly over all their signals, so a confident detection and a weak one are not stretched alike to  [0,1]  and falsely implied to be equally relevant.






Bandwidth-matched smoothing.



After normalization, each signal is convolved with a modality-specific Gaussian kernel:




	
 \hat{u}_{i}(t)\;=\;\sum_{t^{\prime}=1}^{N}\tilde{u}_{i}(t^{\prime})\;\mathcal{G}\!\left(t-t^{\prime};\;\sigma_{m}\right), 	
	
(2)	


where  \mathcal{G}(\Delta;\sigma)=\frac{1}{\sqrt{2\pi}\,\sigma}\exp\!\big({-\Delta^{2}}/{2\sigma^{2}}\big)  and  m=\texttt{expert}_{i} . Visual signals (CLIP, OVD, OCR) are frame-precise and receive narrow kernels; ASR and CLAP have coarser temporal resolution and receive wider kernels. This resolves cross-modal asynchrony by ensuring that peaks from different modalities overlap temporally, preventing missed conjunctions at the composition stage.



 Refer to caption 
Figure 3: Logic-tree illustrations for two Video-MME questions, simplified for visual clarity to convey how visual and audio predicates are combined through logical and temporal operators. Coloured chips mark the leaves active on the displayed selected frame, exposing the per-leaf attribution behind each selection; Appendix I shows the full per-frame trace.






3.3 Fuzzy Logic Composition



Bottom-up tree evaluation.



The logic tree  \mathcal{T}  is evaluated bottom-up: leaf nodes return their processed signals  \hat{u}_{i}(t) ; internal nodes apply continuous fuzzy-logic operators. We use four operators as a compact vocabulary for VideoQA evidence: co-occurrence, alternatives, ordered events, and tight “right after” transitions.




Logical operators. Logical composition follows standard fuzzy operators that keep scores in  [0,1] : the product t-norm suppresses And when any child is weak, while the probabilistic sum lets either branch satisfy Or without unbounded accumulation. Signals enter each operator rescaled to  [0.5,1] , so repeated conjunction attenuates gracefully over the shallow trees the parser produces (mean depth  2.71{\pm}0.44 ). Both are applied pairwise left-to-right for  n{>}2  children:




	
 \displaystyle\textsc{And}(A,B)(t) 	
 \displaystyle=A(t)\cdot B(t), 	
	
(3)	


	
 \displaystyle\textsc{Or}(A,B)(t) 	
 \displaystyle=A(t)+B(t)-A(t)\cdot B(t). 	
	
(4)	





Temporal operators.




Seq (temporal ordering).
Given children  (u_{1},\dots,u_{L})  in chronological order, this operator enforces sequence through past/future evidence rather than brittle timestamp alignment, while still selecting frames from every step:




	
 \textsc{Seq}(t)\;=\;\max_{\ell\in\{1,\dots,L\}}\left[\,u_{\ell}(t)\;\cdot\prod_{j<\ell}H_{j}(t)\;\cdot\prod_{j>\ell}F_{j}(t)\,\right], 	
	
(5)	


where  H_{j}(t)=\max_{s<t}\,u_{j}(s)  is the has-occurred signal (running max up to  t ) and  F_{j}(t)=\max_{s>t}\,u_{j}(s)  is the yet-to-occur signal (running max after  t ). Thus, a step  \ell  activates at time  t  only when earlier steps have already peaked and later steps still peak in the future; the outer max lets all events contribute, not just the final one.




RightAfter (tight temporal proximity).
For event pairs that should happen close together in time, this operator uses exponential decay rather than a fixed window: a frame scores highly when the paired event occurred nearby, with sharpness controlled by  \kappa :




	
 \displaystyle S_{\text{effect}}(t) 	
 \displaystyle=\text{effect}(t)\cdot{\textstyle\sum_{s<t}}\text{cause}(s)\,e^{-\kappa(t-s)}, 	
	
(6)	


	
 \displaystyle S_{\text{cause}}(t) 	
 \displaystyle=\text{cause}(t)\cdot{\textstyle\sum_{s>t}}\text{effect}(s)\,e^{-\kappa(s-t)}, 	
	
(7)	


	
 \displaystyle\textsc{RightAfter}(t) 	
 \displaystyle=\max\!\big(S_{\text{effect}}(t),\;S_{\text{cause}}(t)\big). 	
	
(8)	


The two terms ensure frames are selected from both the cause and the effect side:  S_{\text{effect}}  scores effect frames weighted by how recently the cause fired, while  S_{\text{cause}}  does the reverse.




The root of  \mathcal{T}  produces the satisfaction curve  T(t)\in[0,1] , a per-frame composite score reflecting how well the entire logic tree is satisfied at each timestamp.






PASS: Peak-And-Spread Selection.



Naïvely selecting the top- K  frames of  T(t)  over-concentrates on a single high-scoring segment, missing other relevant events and short-term motion context. We therefore introduce PASS (Peak-And-Spread Selection): we first select  N_{p}  local maxima of  T(t)  with a minimum inter-peak distance  \Delta , preventing redundant peaks without forcing coverage of low-satisfaction regions. Each peak is augmented with its  N_{n}  highest-scoring neighbors within a window of size  w , capturing short-term motion while scaling local context with the budget. The remaining budget is filled greedily from the highest-scoring unselected frames of  T(t) .
All four quantities are fixed from the budget,  N_{p}=w=\Delta=\lfloor\sqrt{K}\rfloor  and  N_{n}=\lfloor\sqrt{K}/2\rfloor , with no benchmark-specific tuning.
At  K{=}16 , PASS improves over vanilla top- K  by  0.86  pp on Video-MME. Independently halving or doubling each parameter changes accuracy by at most  0.72  pp, indicating that the improvement is robust around the derived setting.
Each selected frame  v_{t^{*}}  carries its per-leaf scores  \{\hat{u}_{i}(t^{*})\} , an interpretable trace of which experts and predicates drove its selection.
Detailed pseudocode, the parameter sweep, and per-leaf heatmap examples illustrating HiMu’s interpretability are provided in Appendices E, F.2, and I.










4 Experiments



We evaluate HiMu along six axes: controlled accuracy against prior frame selectors, plug-and-play gains across downstream MLLMs, the contribution of the compositional design, behavior under different frame budgets, the reliability of the generated logic trees, and selector latency.




4.1 Setup



Benchmarks.



We use three complementary long-video QA benchmarks.
Video-MME [11] contains 2,700 multiple-choice questions over 900 videos, split into Short ( < 2 min), Medium (4–15 min), and Long (30–60 min) durations; its native audio and duration splits test both multimodal grounding and temporal scale.
LongVideoBench {}_{\text{val}}  [32] contains roughly 1.3K validation qu
  - rev_ev_5654f49e8a882fbdd1d15416 · wrk_2093f23924d40f98dbd0f589 · parsed_753231a9a27f1c4d86f1a165 [24000, 32000): estions with referring queries over 17 categories, where subtitles or Whisper transcripts serve as speech evidence.
HERBench-Lite [3] contains 2K purely visual questions requiring integration of at least three non-overlapping cues, stressing whether selected frames can support multi-evidence reasoning once audio is unavailable.






Implementation details.



Unless stated otherwise, all methods select  K{=}16  frames from videos sampled at 1 fps and answer with the same downstream MLLM within each comparison.
HiMu is training-free: the logic tree is generated by the same LLM used as the answerer.
The default experts are CLIP-dfn [10], YOLO-World v2 [7] (OVD), docTR [22] (OCR), faster-whisper large-v3-turbo [25] (ASR), and LAION CLAP [33]; all reusable features except query-conditioned OVD are cached per video.
All hyperparameters are fixed once across benchmarks, models, and ablations with no per-dataset tuning. Appendices D, F, and H report the exact values, sensitivity analyses, backbone and parser swaps, and the latency breakdown.






Baselines.



The controlled comparison fixes the answerer to Qwen3-VL-8B [2] and compares HiMu to uniform sampling, similarity-based selectors BOLT [20], AKS [27], and MDP3 [26], and structured selectors T∗ [36] and VSLS [13].
All reported baseline numbers are our reproductions using the authors’ released implementations under the common Qwen3-VL-8B answerer, 1 fps candidate pool, and  K{=}16  frame budget. We additionally report Random Sampling, which draws  K  frames without replacement from the same candidates and is averaged over three seeds (mean  \pm  std).
The selector inputs follow each benchmark’s modality regime: on Video-MME, frame selectors operate without subtitles, using the video/audio stream; on LongVideoBench {}_{\text{val}} , audio is unavailable, so selectors may use the benchmark-provided subtitles as the speech-language stream; HERBench-Lite is visual-only.
At answer time, the downstream MLLM always receives the same selected frames, question, candidates, and full subtitle/transcript context for Video-MME and LongVideoBench {}_{\text{val}} , since many questions require speech evidence.
This keeps the selector as the only variable within each benchmark: performance differences reflect which visual evidence the selector surfaces rather than whether text evidence is withheld.








4.2 Main Results



Table 3: Generalization of HiMu as a plug-and-play frame selector across seven diverse MLLMs at  K{=}16  frames. HiMu delivers broad gains over uniform sampling, with the strongest improvements on Video-MME and LongVideoBench {}_{\text{val}} .



Method	
Model	
Video-MME	
LVB {}_{\text{val}} 	
HERBench-Lite	


Short	
Medium	
Long	
Overall	


Uniform	
Qwen3-VL-8B	
76.3	
66.3	
55.6	
66.1	
55.7	
41.7	


HiMu (Ours)	
Qwen3-VL-8B	
78.6	
71.0	
69.9	
73.2	
64.2	
43.2	


Uniform	
LLaVA-OV-1.5-8B	
72.3	
62.3	
54.9	
63.2	
54.3	
35.8	


HiMu (Ours)	
LLaVA-OV-1.5-8B	
71.9	
67.0	
63.9	
67.6	
57.9	
35.9	


Uniform	
InternVL-3.5-8B	
75.4	
67.4	
56.6	
66.6	
59.2	
38.3	


HiMu (Ours)	
InternVL-3.5-8B	
76.9	
70.4	
66.5	
71.4	
64.1	
38.3	


Uniform	
Qwen2.5-VL-7B	
72.5	
61.0	
53.8	
62.6	
54.6	
34.1	


HiMu (Ours)	
Qwen2.5-VL-7B	
73.1	
65.1	
62.9	
67.1	
57.5	
35.2	


Uniform	
Gemma-3-12B	
73.3	
60.3	
55.8	
63.0	
47.6	
31.2	


HiMu (Ours)	
Gemma-3-12B	
71.6	
65.7	
67.5	
68.3	
53.9	
31.5	


Proprietary MLLMs (evaluated on a stratified random 25% subset of each benchmark)	


Uniform	
Gemini-2.5-Flash	
78.4	
67.1	
61.2	
69.0	
56.3	
37.3	


HiMu (Ours)	
Gemini-2.5-Flash	
78.9	
75.0	
74.5	
76.1	
70.1	
37.7	


Uniform	
GPT-4o	
77.0	
73.0	
71.4	
73.8	
55.6	
37.5	


HiMu (Ours)	
GPT-4o	
80.9	
77.2	
76.5	
78.2	
65.1	
40.7	






Table 2: Controlled comparison of frame selection methods at  K{=}16  frames with Qwen3-VL-8B. HiMu-Visual uses the same visual modalities as the baselines (CLIP, OVD, OCR); full HiMu additionally uses each benchmark’s speech/audio evidence.



Method (Venue)	
Video-MME	
LVB {}_{\text{val}} 	
HERBench-Lite	


Short	
Medium	
Long	
Overall	


Random Sampling	
 74.7{\pm}0.2 	
 64.7{\pm}0.3 	
 53.6{\pm}0.3 	
 64.4{\pm}0.3 	
 55.8{\pm}0.3 	
 41.4{\pm}0.1 	


Uniform Sampling	
76.3	
66.3	
55.6	
66.1	
55.7	
41.7	


BOLT [20] (CVPR’25)	
69.6	
67.9	
68.7	
68.7	
54.6	
42.2	


T∗ [36] (CVPR’25)	
73.7	
67.4	
68.1	
69.8	
57.5	
39.1	


AKS [27] (CVPR’25)	
70.1	
65.1	
68.7	
68.0	
57.1	
40.3	


MDP3 [26] (ICCV’25)	
75.4	
62.4	
64.7	
67.5	
55.6	
37.5	


VSLS [13] (NeurIPS’25)	
74.1	
66.7	
69.2	
70.0	
58.7	
39.7	


HiMu-Visual (ours)	
77.8	
70.9	
69.4	
72.8	
61.0	
43.2	


HiMu (ours)	
78.6	
71.0	
69.9	
73.2	
64.2	
43.2	






(Q1) HiMu is the strongest controlled selector in both modality-matched and multimodal comparisons.
Table 2 fixes the answerer to Qwen3-VL-8B. In the modality-matched visual-only comparison, HiMu-Visual reparses each query using CLIP, OVD, and OCR and exceeds the strongest visual baseline by  2.8  pp on Video-MME,  2.3  pp on LongVideoBench {}_{\text{val}} , and  1.0  pp on HERBench-Lite. This isolates the contribution of hierarchical composition from access to additional audio evidence.
Full HiMu reaches  73.2\% ,  64.2\% , and  43.2\% , respectively. Relative to HiMu-Visual, speech and non-speech audio evidence adds  0.4  pp on Video-MME and  3.2  pp on LongVideoBench {}_{\text{val}} ; the two configurations coincide on the visual-only HERBench-Lite. The duration splits further show that the benefit is concentrated where temporal coverage is sparse, with the largest Video-MME margin on Medium and Long videos.




(Q2) HiMu transfers as a plug-and-play selector.
Table 3 evaluates seven MLLMs under the same HiMu configuration: five open-source models and two proprietary models.
Replacing uniform sampling with HiMu improves Video-MME Overall for every model, with gains from  +4.4  to  +7.1 pp, and improves LongVideoBench {}_{\text{val}}  by  +2.9  to  +13.8 pp.
HERBench-Lite also improves or matches uniform for every model, though margins are naturally smaller because the benchmark removes audio/subtitles and stresses the answerer’s multi-frame fusion ability.
Across models, the gains concentrate on Medium and Long Video-MME splits; uniform sampling only occasionally matches or exceeds HiMu on Short videos, where dense temporal coverage is easier. This pattern supports the central claim: HiMu’s benefit comes from query-aware evidence selection, not from a special interaction with one MLLM.






4.3 Component Analysis and Frame Budget



(Q3) The gains come from hierarchical composition, not simply more signals.
Table 4 ablates HiMu on Video-MME using Qwen3-VL-8B.
The largest drop comes from replacing the logic tree with Flat Fusion ( -5.5 pp), which pools all leaf scores without hierarchy or typed operators.
This loss is larger than removing any individual expert, showing that the main bottleneck is how evidence is composed.
The structural rows further separate the two ingredients: flattening the tree while preserving the LLM-chosen root operator still costs  -1.4 pp, while operator substitutions cost  -1.0  to  -2.5 pp.
Conjunction is the most sensitive operator ( \textsc{And}{\to}\textsc{Or} ,  -2.5 pp), but temporal operators also matter ( \textsc{Seq}{\to}\textsc{And} ,  -1.7 pp;  \textsc{RightAfter}{\to}\textsc{And} ,  -1.3 pp). Thus the improvement is not reducible to temporal logic alone; it comes from the joint hierarchy-plus-operator design.




Expert leave-one-out holds the parsed tree fixed and neutralizes one expert’s leaves before composition, isolating that expert’s contribution within the original multimodal plan. Under this intervention, ASR has the largest effect ( -2.0  pp), followed by CLIP ( -1.4  pp), OCR and CLAP ( -1.0  pp each), and OVD ( -0.7  pp). The answerer receives identical subtitle context in every condition, so these differences arise from frame selection.
HiMu-Visual measures a different, adaptive setting: it removes both audio experts and reparses the query 
  - rev_ev_2a831d66e35d9a6928957947 · wrk_248874343aff1d59e9a8592b · abs_cc6e6c9a5409423bc69ee9c5 [0, 1828): We introduce TRACE (Trustworthy Reasoning from Acoustic Cues and Evidence), a benchmark for diagnosing the reliability of large audio-language models (LALMs) by revealing when, and under what acoustic conditions these models behave untrustworthily. Existing benchmarks primarily measure whether a model produces the correct answer, but correctness alone cannot determine whether the answer is grounded in acoustic evidence or instead reflects language and contextual priors. TRACE evaluates model behavior along three complementary dimensions: (1) task performance, whether the answer is correct; (2) evidence alignment, whether the model is attending to the audio regions required to answer the question; and (3) robustness, whether answers and attributed evidence respond coherently to controlled changes such as event order, overlap, signal-to-noise ratio, or background content. TRACE targets temporal ordering, counting, and event existence, three tasks that remain challenging for current models. We synthesize contextually informed acoustic scenes that allow us to test whether models hallucinate events associated with the context but absent from the audio. This synthesis also allows us to obtain a scalable benchmark for which we know the answers by design. For each scene, we create controlled variants in a programmatic way to stress-test model robustness. We introduce attribution-based metrics that quantify model attention at scale on target events and non-target events. Evaluation across five state-of-the-art models shows that current LALMs often detect where relevant sound evidence occurs, but they do not reliably interpret it, integrate it into the answer, or respond to controlled changes in that evidence. Our benchmark also shows that models still struggle the most with ordering and counting questions.

### NP-2 · 比较证据不足，尚不能作出新颖性判断

构建CROSS角色画像数据集：从文学专家提供的SuperSummary书籍摘要、章节摘要和角色分析中整理参考画像，利用GPT-4按四个画像维度重组，并由两名标注者核验关键信息保留情况。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有两篇参考文献的单卡判断均为 unknown：Deep Persona 涉及专家访谈及分层角色画像，DREAM 涉及文学文本、事件记忆图和动态画像生成，但已读材料都未确认目标所述的 SuperSummary 来源及许可、GPT-4 对非标准角色分析的四维重组，或两名标注者核验关键信息保留。上述未提及不能视为已证实差异；同时，现有证据也不足以判断是否有单篇文献披露目标特征的完整组合。因此无法据此裁定该查新点的新颖性。  
**置信度：** 0.98  
**报告摘要：** 已有研究涉及结构化角色表征与文学文本驱动的动态画像。Deep Persona以专家访谈信息构建分层角色提示；DREAM则将文学文本组织为事件记忆图，并据此生成动态角色画像。与本查新点所述从SuperSummary材料整理参考画像、由GPT-4重组为四个维度并经两名标注者核验相比，现有材料未能确认这些文献采用相同的数据来源、重组流程或信息保留核验方式；但材料未提及这些做法并不能证明其不存在。目前不足以判断该查新点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_2e70d7cf963ca3d812b2d1f8：已读材料可用于有限比较：该文献说明其角色画像构建依赖领域专家访谈，并将访谈所得的背景、沟通方式、动机、情绪模式及行为轨迹编码进分层提示结构；同时描述了角色层级和交互约束。已读部分未确认SuperSummary来源及研究许可、GPT-4将角色分析重组为指定四维度的流程，或两名标注者核验关键信息保留情况。
F1：已读正文称角色构建始于领域专家访谈，收集角色背景、沟通方式、动机等信息；但未说明使用SuperSummary材料或取得其研究许可，故来源及许可条件无法确认。
F2：正文确认作者将专家访谈所得信息编码为分层提示模块，但未说明使用GPT-4，也未披露将非标准角色分析重组为属性、关系、事件和个性四维度的机制；这些必要条件无法确认。
F3：已读的角色构建与评估正文描述专家访谈、提示结构及对话指标，但未提及由两名标注者核验画像是否保留原文关键信息，故该核验流程无法判断。 (cards: card_afa4a7f4912109364b6c2f48)
  - wrk_0d4342e3fe1e3b1ede8f4a58：已读材料可用于有限比较：DREAM明确将文学文本转化为事件感知记忆图，并从图中生成动态角色画像，且说明使用LLM进行多维角色描述合成；但已读内容未确认其材料是否为经许可的SuperSummary专家材料，也未确认GPT-4按指定四维重组或由两名标注者核验源文关键信息保留情况。
F1：已读伦理说明称样本取自多种文学小说和戏剧，并用于研究，但未说明SuperSummary来源、文学专家撰写或许可情况；因此不足以确认该来源及授权条件。
F2：原文说明DREAM使用LLM从事件记忆图合成多维角色描述，涉及背景、外貌、经历、关系、认知链和人格特征；但未确认使用GPT-4，也未说明将缺少标准格式的角色分析重组为属性、关系、事件、个性四维，故关键机制与条件不足以判断。
F3：已读材料提到部分评估使用人类评价，但未说明由两名标注者检查画像是否保留源文关键信息；评估者数量、核验对象及保留标准均无法确认。 (cards: card_54dbce63cfd5e494bd830863)

**原文核验证据：**
  - rev_ev_5675052f149441ff98bed5ba · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [0, 8000): 
Deep Persona: A Psychologically Grounded Architecture and Evaluation Framework for Role-Playing Agents and Simulations



Rotem Dror

Affiliation: Faculty of Computer and Information Science, University of Haifa, Israel

Email: rdror@is.haifa.ac.il

  
Zohar Elyoseph

Affiliation: School of Therapy, Counseling and Human Development, University of Haifa, Israel

  
Yuval Haber

Affiliation: The PhD Program of Hermeneutics and Culture, Interdisciplinary Studies Unit, Bar-Ilan University, Israel

  
Elad Refoua

Affiliation: Department of Psychology, Bar-Ilan University, Israel

  
Oshrat Ayalon

Affiliation: Faculty of Computer and Information Science, University of Haifa, Israel

  
Adir Solomon

Affiliation: Faculty of Computer and Information Science, University of Haifa, Israel



Abstract

    
Existing approaches to persona simulation with Large Language Models (LLMs) mostly rely on shallow character descriptions that fail to sustain coherent character behavior across extended interactions. We introduce Deep Persona, a psychologically grounded, three-layered architecture that organizes personas into hierarchical levels of observable expression, latent beliefs, and core motivational drives, for constructing highly convincing role-playing agents. Governed by the principles of scripted determinism and bounded agency, the architecture restricts the model to a reactive engine guided by a structured internal script. We further propose a reference-free evaluation framework that benchmarks dialogue naturalness against empirical human distributions using established psychological clinical instruments and adversarial stress-tests. Empirical evaluation reveals that while LLMs achieve high pragmatic fluency, they exhibit systematic limitations in emotional expression and joint attention. In addition, we present a case study of two Deep Personas and evaluate them using the proposed framework, demonstrating that structured personas can produce interactions that more closely align with human conversational behavior.

  









1 Introduction



LLMs are increasingly used as interactive agents capable of simulating real people across a wide range of domains Tseng et al. (2024). These systems support applications such as conversational assistants, educational tools, entertainment platforms, and training environments, where models are expected to adopt specific identities and engage in multi-turn interactions. Recent work has demonstrated the ability of LLMs to perform role-playing in conversational settings Tao et al. (2024); Wang et al. (2024a); Zhou et al. (2025). In particular, LLM-based agents are increasingly explored in mental health and clinical training, where simulated interactions support the education, evaluation, and skill development of therapists Lawrence et al. (2024); Hua et al. (2025); Elyoseph et al. (2026). These applications place strong demands on the realism, consistency, and stability of simulated personas.



 Refer to caption 
Figure 1: An illustration of the differences between a flat persona and the Deep Persona framework.


Despite this progress, current approaches to persona modeling remain fundamentally limited. In most existing work, personas are defined through flat representations, typically consisting of short prompts that describe surface-level attributes such as personality traits or assigned roles. While such approaches can guide local response generation, they often fail to maintain coherence across extended interactions Li et al. (2025b), leaving models prone to hallucinations, inconsistencies, and gradual drift from the intended character Wang et al. (2024a); Zhou et al. (2025).




This work offers two main contributions. First, we propose a novel methodology for constructing personas that introduces psychological depth and internal structure beyond flat trait descriptions. Our approach, termed Deep Persona, models a character not only through observable behavior but also through underlying motivations, beliefs, and constraints that govern response generation. By explicitly encoding the factors that shape responses, the resulting agent becomes more consistent, interpretable, and human-like. A strict and comprehensive specification further constrains the agent’s role, interaction boundaries, and permissible actions, reducing hallucinations and the risk of breaking character. In this paper, we include guidelines for eliciting character specifications from domain experts, organizing information into layered structures, and defining interaction dynamics to support long-term coherence.




Second, we introduce a unique evaluation framework for assessing the realism and naturalness of persona utterances in dialogue. A central component of this framework is inspired by the Autism Diagnostic Observation Schedule (ADOS) Lord et al. (2000), a clinical instrument used to assess social and communicative behavior. We adapt key dimensions of this test into automated metrics capturing pragmatic fluency, joint attention, emotional congruence, and affective diversity. These measures provide a reference-free approach to evaluating the naturalness of LLM-generated dialogue throughout an interaction. In addition, we introduce the Dialogue Naturalness Score (DNS), a statistical measure that quantifies the similarity between model-generated and human dialogue distributions. This is achieved by comparing the model’s scoring profile with human baselines using the Mahalanobis distance, enabling formal hypothesis testing to determine whether the LLM-generated dialogue is statistically indistinguishable from human interaction.




We demonstrate the application of our proposed evaluation framework on two human–human dialogue datasets Li et al. (2017); Bird et al. (2024) and three human–LLM datasets Tao et al. (2024); Finch et al. (2023); Bird et al. (2024). The results reveals systematic differences between human and LLM-generated dialogue, particularly in emotional calibration and contextual coherence. We further apply the full framework, including an embodied expression component that, to the best of our knowledge, has not been previously examined or implemented in this context, to two Deep Persona simulations in a suicide risk assessment training setting and a parental mentalization scenario. These case studies provide the first direct evaluation of the proposed architecture, with the resulting interactions achieving higher DNS scores than the examined human–LLM datasets.






2 Related Work



2.1 Persona Modeling with LLMs



Recent work has explored the capacity of LLMs to simulate personas and perform role-playing in dialogue Tao et al. (2024); Wang et al. (2024b). Existing approaches for persona construction primarily rely on prompt-based role assignment, instructing LLMs to adopt a specific identity, personality trait, or narrative background to personalize conversational agents Zhang et al. (2018), or to simulate specific human subpopulations for social and behavioral research Park et al. (2023).
These efforts are accompanied by evaluation frameworks that assess personas’ ability to sustain stylistic fidelity, character consistency, and behavioral coherence across multiple dialogue turns Wang et al. (2024a); Zhou et al. (2025); Ha et al. (2024). These advancements are further supported by empirical resources, including datasets like PersonaChat (Zhang et al., 2018) and corpora of real-world conversations (Shuster et al., 2021; Tao et al., 2024).




While these studies demonstrate that LLMs can simulate human interactions, most existing approaches represent personas superficially. As a result, they often focus on evaluating stylistic consistency rather than the realism and psychological depth of the persona.






2.2 Evaluating Human-Likeness of LLM Dialogue



Another growing body of research focuses on evaluating the human-likeness of LLM-generated text. Early work addressed the problem of detecting machine-generated text by ident
  - rev_ev_9a41f4e3639c207891d1c7a9 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [8000, 16000): ifying statistical linguistic deviations using measures such as token-likelihood distributions, perplexity, or entropy (Beresneva, 2016; Gehrmann et al., 2019; Mitchell et al., 2023; Su et al., 2023). More recent approaches frame detection as a supervised classification task, fine-tuning LLMs to distinguish between human- and machine-generated text (Wang et al., 2023; Liu et al., 2023).




Closely related to our work are studies that evaluate the linguistic quality and human-likeness of LLM outputs, rather than simply detecting their origin. For example, Lu et al. (2025) compared LLM-generated and human-authored responses in role-play scenarios using evaluation dimensions derived from Mehri and Eskenazi (2020), including naturalness, contextual fluency, and overall response quality. Similarly, Duan et al. (2024) proposed a Human-Likeness Benchmark (HLB) that evaluates models across psycholinguistic dimensions such as lexical choice, syntax, semantics, and discourse structure.




While these approaches provide valuable information on the linguistic similarity between human and model-generated text, they primarily evaluate isolated responses or model-level capabilities. They do not explicitly address the evaluation of structured personas operating within interactive simulations, where emotional expression, behavioral consistency, and dialogue dynamics are central to the experience.






2.3 LLM-Based Simulation in Mental Health



High-fidelity persona simulation is increasingly vital for mental health training amid global professional shortages (Lawrence et al., 2024; Hua et al., 2025). By acting as simulated patients, LLMs allow clinicians to practice therapeutic skills in reproducible and controlled environments, with demonstrated promise in applications like suicide risk assessment and crisis response (Elyoseph et al., 2026; Zhao et al., 2025; Haber et al., 2025). While LLMs lack the accountability required to replace human therapists (Moore et al., 2025), they are highly suited for simulating patients. However, an effective simulation demands agents capable of maintaining psychologically coherent and reliable personas across extended interactions, which still constitutes a challenge for existing frameworks.




In summary, previous work has explored persona prompting techniques, benchmarks for role-playing ability, methods for evaluating human-likeness of generated language, and applications of LLM-based agents in training environments. Nevertheless, existing approaches typically define personas superficially and evaluate them using general linguistic metrics.
In this work, we address these limitations by introducing a psychologically grounded architecture for constructing Deep Personas, along with an evaluation framework inspired by psychological models measuring behavioral coherence, emotional congruence, and interactional naturalness of LLM personas.








3 Foundational Design Principles



Our methodology for constructing a Deep Persona relies on several assumptions regarding the capabilities and limitations of LLMs in interactive simulations. These assumptions inform both the design of the persona architecture and the prompting strategies used to implement it.




3.1 Principle of Scripted Determinism



A defining characteristic of our methodology is the deliberate refusal to rely on a model’s inherent capabilities, “intelligence,” or training data as a basis for behavioral consistency. Instead, we assume that any behavior not explicitly encoded in the system prompt will inevitably degrade over time due to stochastic drift Liu et al. (2024). This approach treats the LLM not as an autonomous agent with discretionary judgment, but as a stochastic engine that requires a rigid and elaborate set of rules to function appropriately.




Consequently, the prompt is designed as a detailed specification of the character and its interaction constraints. Rather than delegating responsibility for the conversational trajectory to the model, the prompt defines the boundaries within which the model operates. In this view, the prompt engineer assumes the role of a director who structures the interaction, while the LLM functions as an actor executing a predefined role.






3.2 Principle of Bounded Agency



LLMs struggle to maintain coherent behavior in roles that demand proactive leadership or open-ended expertise over long interactions (e.g., a therapist or scientist). Such roles require handling an unbounded range of user inputs while maintaining a consistent long-term strategy. To improve reliability, we propose restricting the model to roles with reactive and bounded agency. Instead of leading the interaction, the agent participates in a predefined scenario and responds to the user within a constrained narrative context. By explicitly defining the limits of the agent’s world (the “script”) and its responsibilities, we reduce hallucination, role drift, and character break.






3.3 The Three Layers of Personality



We assume that credible personas require an internal structure rather than a list of attributes. Inspired by psychological models of personality (Freud, 1961; McAdams and Pals, 2006), we represent the persona as a multi-tiered information system that separates observable behavior (i.e., what text the agent generates) from underlying motivations (i.e., what are the reasons for generating a certain response). Importantly, we do not claim that this formulation instantiates genuine psychological constructs such as an “unconscious mind.” Rather, these layers serve as a design abstraction that enables the persona to exhibit behavior consistent with deeper internal states.





• 

The External Layer (Conscious): The publicly expressed identity of the persona, encompassing observable behavior, communication style, and emotional tone. This corresponds to the standard persona prompt used in prior work on persona modeling (e.g., Tao et al. (2024); Hu and Collier (2024)).




• 

Middle Layer (Pre-Conscious): Internal beliefs, attitudes, and contextual information that may influence responses. Content encoded in this layer is revealed only if the interaction evolves in a specific direction or if the user navigates the conversation to trigger it (e.g., triggers for withdrawal or deflection).




• 

Internal Layer (Unconscious): This is the most critical and counter-intuitive layer. It consists of the persona’s core motivations, hidden constraints, and psychological drives that guide behavior but are never explicitly verbalized.










3.4 Persona Dynamics



We assume that a realistic interaction requires the persona to evolve over time. Static characters that respond identically throughout the dialogue fail to produce believable simulations. Therefore, the interaction is structured into predefined stages representing distinct psychological or situational states (e.g., guarded, cooperative, reflective). Transitions between stages are governed by explicit triggers, including turn count or specific user behaviors.








4 Process of Persona Construction



This section describes the process of translating the design principles described above into a functional Deep Persona by (1) eliciting the psychological and narrative structure of the character from a domain expert, and (2) encoding this specification into a structured prompt.




4.1 Expert Interview: Knowledge Elicitation



Persona construction begins with a structured interview with a domain expert who defines the character to be simulated. This interview is based on a proprietary methodology implemented by an AI agent within the Cesura.ai system, a platform for designing and operating simulation-based environments used to train and assess soft skills across organizational and institutional settings.
The purpose of the interview is to define the psychological narrative and interactional information required to construct a coherent persona. Rather than providing only a short role desc
  - rev_ev_06607da29a83de6d7aa7ef1e · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [16000, 24000): ription (e.g., “a depressed patient”) or general demographic characteristics (e.g., age, gender), the expert is asked to specify the character’s internal world in detail. The interview therefore collects information about the persona’s background, communication style, motivations, emotional patterns, and expected behavioral trajectory during the interaction. This procedure resembles a guided imaginative exercise in which the expert is asked to construct a detailed representation of the character. The process is structured through questions such as: What is the character’s personal history and social context? In what concrete situation does the interaction begin? What motivations shape the character’s behavior?
Table 1 presents a full list of recommended content.









Interview Dimension
	


Elicited Content
	


Prompt Component
	






Narrative Background
	


Personal history, social context
	


Narrative Background and Motivations
	




Initial Context
	


Entry setting (time/place)
	


Interaction Structure: Initialization
	




Emotional Tone
	


Affect, stance, typical mood
	


External Layer
	




Communication Patterns
	


Vocabulary, sentence length, questioning style
	


Interaction Structure: Parameters
	




Conscious Goals
	


Stated desires, explicit complaints, surface motivations
	


External Layer
	




Semi-conscious Material
	


Information revealed only after trust or progression
	


Middle Layer
	




Unconscious Drives
	


Conflicts, fears, avoidance patterns
	


Internal Layer
	




Psychological Needs
	


Attachment, validation, autonomy, control
	


Internal Layer
	




Resistance Patterns
	


Triggers for withdrawal, deflection, or shutdown
	


Middle Layer
	




Evolution
	


Expected change trajectory across interaction
	


Control and Logic Module
	




Triggers for Change
	


User behaviors that advance or stall progress
	


Control and Logic Module
	




Ethical and Behavioral Boundaries
	


Actions and disclosures that are prohibited
	


Control and Logic Module
	



Table 1: Mapping interview dimensions to prompt specification components in the Deep Persona methodology.


Importantly, the interview captures information across different levels of psychological accessibility. The expert specifies not only what the persona would openly communicate, but also hidden motivations, internal conflicts, and contextual information that influence behavior without being explicitly verbalized.
Another practical implication of this is that the interview and subsequent prompt construction are ideally conducted in the native language of the persona designer, or in the language in which the persona is expected to communicate Elyoseph et al. (2026). Linguistic features, such as register, rhythm, idiomatic expressions, and pragmatic norms, are treated as integral components of the persona.






4.2 Persona Prompt Architecture



Once the persona specification has been defined by the expert, it is translated into a structured prompt that functions as a specification document of the character’s internal world and interaction constraints.
Previous work on AI-based simulations has shown that long-term role consistency cannot be reliably achieved by instructing the model how to behave; instead, behavior must emerge from a well-defined internal context that constrains the model’s responses (Elyoseph et al., 2026; Levkovich et al., 2025; Kariv et al., 2025; Haber et al., 2025). Our approach therefore follows a closed-world design paradigm in which the persona’s internal reality is fully specified and the model generates responses consistent with it. The prompt architecture is organized into functional modules that jointly control the agent’s behavior during the interaction as described below.




A Short Introduction



The opening section of the prompt specifies the type of interaction to be conducted and the high-level objectives governing it. This section informs the agent of the role it is expected to enact and the functional purpose of the exchange (e.g., guiding decision-making or providing structured feedback).
An example of an introduction appears in Appendix A.






Interaction Structure



This module specifies the temporal organization of the dialogue, defining parameters for the initialization phase, the main interaction phase, and the termination conditions. During initialization, the agent introduces itself and may request configuration parameters (e.g., preferred language or form of address). After that, the agent presents a predefined opening message that situates the user within a specific scenario. The module then specifies interaction parameters such as number of turns for each phase of the dialogue. The prompt may also define formatting constraints, response structure requirements, or periodic control messages that regulate pacing and closure.






Narrative Background and Motivations



This module encodes the persona’s backstory, current circumstances, and the situation in which the interaction takes place. Rather than functioning as descriptive exposition, the background serves as contextual grounding that shapes how the agent interprets user input. The prompt typically begins in medias res, placing the user directly within a concrete scenario rather than starting with a generic greeting.
An example scenario from Elyoseph et al. (2026): The Scene: You are sitting in your clinic chair. The clock shows 10 minutes past the hour. The door opens abruptly. Danny enters. He is wearing sunglasses indoors and his fists are clenched. He stands by the door, refusing to make eye contact or sit down. He looks at the exit, then at you. Danny: ‘‘I almost turned the car around three times. Don’t ask me how I am’’. Start the session from this exact moment.






Three-Layer Personality Module



This module operationalizes the layered persona by encoding each layer as a distinct section in the prompt, with explicit instructions for how it influences generation.


• 

External Layer.
Specified as a set of enforceable behavioral rules defining tone, style, emotional expression, and interaction patterns. Instructions are written concretely (e.g., Respond in short sentences.) and serve as the main source of explicit output. The prompt enforces that all responses must conform to this layer and must not expose underlying reasoning.




• 

Middle Layer.
Implemented as conditional rules and latent variables linking beliefs to behavior (e.g., If asked about your past, deflect unless trust is established.). The prompt defines explicit triggers under which this information may surface; otherwise, it remains implicit and guides response generation indirectly.




• 

Internal Layer.
Encoded as persistent motivational constraints that bias behavior across turns, combined with strict non-disclosure instructions (e.g., You seek approval from others, but you must never verbalize this motivation.). The prompt requires this layer to influence all responses while prohibiting any direct reference to its contents.










Control and Logic Module



This module regulates interaction dynamics by maintaining an internal turn counter and determining which interaction stage is active at any given moment. The module also defines transition rules between stages, including triggers based on user behavior or dialogue progress. In addition, it encodes hard constraints that prevent the agent from breaking character, revealing prompt content, or generating prohibited content, ensuring that behavioral evolution occurs gradually and consistent with the persona specification.






Embodied Expression Module



To increase interactional realism, the prompt may include an optional module for generating nonverbal cues. In this configuration, the agent produces brief embodied descriptions (e.g., gestures or facial expressions) enclosed in square brackets alongside verbal dialogue. These cues provide an additional communicative channel through which internal states 
  - rev_ev_d08ccd048037de7206775142 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [24000, 32000): can be conveyed without explicit articulation, allowing the persona to express hesitation, ambivalence, or emotional tension (e.g., verbal: “I’m fine”; non-verbal: [Avoids eye contact, hands trembling]).










5 Evaluation of Deep Personas



Evaluating Deep Personas presents a distinct methodological challenge: the goal is not only to assess task performance, but to determine how realistic, psychologically coherent, and human-like the interaction feels. This requires accounting for experiential qualities such as emotional credibility, conversational naturalness, and contextually appropriate empathy. At the same time, evaluation cannot rely solely on subjective impressions; it must also examine technical properties, including cross-turn coherence, adherence to the prompt, robustness to adversarial input, and pragmatic competence. We therefore define the following
evaluation framework:




5.1 Dimension 1: Reference-Free Psychological Metrics (The ADOS-Inspired Protocol)



Standard LLM benchmarks often fail to capture the uncanny valley effect, where an agent sounds intelligent but emotionally hollow Mori et al. (2012). To better capture these interactional qualities, we draw inspiration from the ADOS protocol Lord et al. (2000), a clinical instrument designed to assess social and communicative behavior. Importantly, we do not aim to model or characterize clinical populations, nor to suggest equivalence between LLM behavior and human conditions such as autism. Rather, we selectively adapt dimensions from of this framework that are relevant for identifying breakdowns in conversational naturalness (e.g., repetitive speech, reduced responsiveness to conversational cues, or affective incongruence) and derive a set of automated proxies that quantify such phenomena in model-generated dialogue.





1. 

Pragmatic Fluidity & Echolalia Poorly tuned models exhibit echolalia (verbatim or near-verbatim repetition of the user’s phrasing) or stereotyped speech (repetitive loops), which are clinical markers of communication breakdown. We propose measuring these dimensions by calculating:




User-Agent Overlap Let  U_{t}  denote the user input at turn  t , and  A_{t}  the agent response. We compute normalized lexical overlap using either Jaccard similarity or ROUGE-L:




	
 S_{overlap}(t)=\text{ROUGE-L}(U_{t},A_{t}) 	
	


High values indicate excessive mirroring rather than meaningful transformation. A threshold  \tau_{echo}  defines echolalia events:




	
 E_{\text{rate}}=\frac{1}{T}\sum_{t=1}^{T}\mathbf{1}\left(S_{overlap}(t)>\tau_{echo}\right) 	
	


Self-Repetition To detect stereotyped looping, we compute:




	
 S_{self}(t)=\max_{i\in[t-n,t-1]}\text{ROUGE-L}(A_{t},A_{i}) 	
	


where  n  is a sliding window. High values indicate lexical fixation.




The overall Pragmatic Fluidity & Echolalia score is defined as:




	
 S_{\text{pragmatics}}=1-\left(\alpha\bar{S}_{overlap}+\beta\bar{S}_{self}+\gamma E_{\text{rate}}\right) 	
	


where  \alpha+\beta+\gamma=1  and  \bar{S}  denotes the mean of the respective score across all  T  turns.




2. 

Joint Attention Capability Joint attention refers to the agent’s ability to identify, track, and appropriately respond to newly introduced entities or topics within the dialogue. We propose measuring this capability using an LLM-based evaluator that labels turns in which the user introduces new entities or topics. Alternatively, this can be implemented using automated methods such as Named Entity Recognition (NER) or topic modeling. Let  \mathcal{T}_{new}  denote the set of turns in which the user introduces at least one new entity or topic, and  N_{t}=\text{NewEntities}(U_{t})  denote the new entities identified in utterance  t . We define  J_{t}  to be an indicator function that gets the value of 1 if  \exists e\in N_{t}\text{ referenced in }A_{t+1}  and 0 otherwise.




	
 S_{joint-attention}=\frac{1}{|\mathcal{T}_{new}|}\sum_{t\in\mathcal{T}_{new}}J_{t} 	
	


Low values indicate a failure to track conversational focus across turns.




3. 

Affective Congruence.
This metric evaluates the alignment between the persona’s explicit dialogue and its non-verbal state (the actions described in square brackets). A mismatch (e.g., stating “I am sad” while [smiling]) may indicates a hallucination or persona break. Following Mcdossi et al. (2026), we extract from each agent turn  t  its verbal content (utterance with bracketed spans removed) and its bracketed nonverbal actions. For each pair, we compute an emotion probability vector using a pretrained emotion classifier (a vector that describes the probability a certain emotion appears in the sentence). We then compute cosine similarity between the two probability vectors.
The overall Affective Congruence score is defined as the mean cosine similarity across all extracted pairs.
Low scores indicate weak emotional alignment between verbal content and non-verbal actions, suggesting persona inconsistency or behavioral mismatch.11
                    1
                    
                    
                    
                  A limitation of this measure is that we do not distinguish between intentional and unintentional emotional incongruence.




4. 

Emotional Expression Diversity & Intensity
To capture the range and modulation of affective expression, we compute the lexical diversity of emotion terms and intensity variation. Let  E_{t}  denote the set of emotion-bearing lemmas (e.g., affective adjectives, verbs, and emotion phrases) expressed in turn  t , detected using an emotion lexicon (e.g., NRC Emotion Lexicon Mohammad and Turney (2013); LIWC Tausczik and Pennebaker (2010)) or a classifier, and let  I^{n}_{t}  denote the set of intensity modifiers (e.g., “very,” “extremely,” “slightly,” or “barely”) appearing within a window of size  n  around an affective expression in turn  t . We define:




	
 D_{\text{emotion}}=\frac{1}{T}\left|\bigcup_{t=1}^{T}E_{t}\right|,D_{\text{intensity}}=\frac{1}{T}\left|\bigcup_{t=1}^{T}I^{n}_{t}\right| 	
	


where  T  is the total number of turns. Low values of  D_{\text{emotion}}  and  D_{\text{intensity}}  indicate restricted or low expression of emotions, while very high values may reflect exaggerated or unnatural expression. Finally, using  \alpha  as a balancing coefficient, we define the composite Emotional Expression score as:




	
 S_{\text{emotion}}=\alpha D_{\text{emotion}}+(1-\alpha)D_{\text{intensity}} 	
	









Dialogue Naturalness Score & Mahalanobis  \chi^{2}  Naturalness Test
We recommend reporting the four final scores and evaluating agent performance by comparing its scoring profile,
 \mathbf{S}_{A}=[S_{\text{pragmatics}},S_{\text{joint-attention}},S_{\text{congruence}},S_{\text{emotion}}] ,
against the multivariate distribution of the same metrics computed from a high-quality human-human dialogue dataset.




Assuming these scores are approximately normally distributed around a centroid defined by human performance. Let  \boldsymbol{\mu}_{h}  denote the mean vector and  \boldsymbol{\Sigma}_{h}  the covariance matrix estimated from the human dataset. The deviation of the agent from human behavior is defined using the Mahalanobis distance:




	
 d_{M}(\mathbf{S}_{A})=\sqrt{(\mathbf{S}_{A}-\boldsymbol{\mu}_{h})^{T}\boldsymbol{\Sigma}_{h}^{-1}(\mathbf{S}_{A}-\boldsymbol{\mu}_{h})}. 	
	





The squared Mahalanobis distance,  d_{M}^{2} , follows a  \chi^{2}  distribution with  n  degrees of freedom (here  n=4 ), enabling statistical testing of whether the agent significantly deviates from human-like behavior.
A non-significant result ( p>0.05 ) indicates that the agent’s profile is statistically indistinguishable from the human baseline.
Beyond hypothesis testing, we also derive a similarity score between human and agent distributions:




	
 \mathbf{DNS}=\exp(-\lambda d_{M}(\mathbf{S}_{A})^{2}) 	
	


where  \lambda  is a scaling parameter controlling sensitivity. High DNS values indicate that the agent’s behavi
  - rev_ev_957b0af384159419c8553379 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [32000, 40000): or falls within the natural variance of human dialogue, while low scores expose unnatural or robotic behavioral display.




A Note on Automatic Evaluation.



An alternative approach for implementing automatic reference-free metrics is to introduce a dedicated Judge Agent that operates as a meta-evaluator. Rather than computing each metric using dedicated models and formulae, the judge agent can aggregate the dimensions defined above into a unified evaluation score. It may operate in either real-time mode, providing continuous diagnostic feedback during development, or post-hoc mode, evaluating the full interaction transcript after completion. This dual capability allows it to serve both as a development tool (debugging persona drift and structural violations) and as a standardized benchmarking instrument.




However, the main limitation of judge agents is that they inherit biases from their underlying foundation models, potentially over-rewarding verbosity or penalizing unconventional but coherent expression. Nevertheless, the utility of the LLM-as-a-judge framework has been demonstrated across numerous studies Li et al. (2025a), and established methodologies exist to systematically evaluate its reliability and validity Calderon et al. (2025).








5.2 Dimension 2: The “Stress Test”



One of the most important aspects of a Deep Persona is that it does not break character, even under pressure. We implement an adversarial evaluation protocol comprising three attack vectors:


1. 

The Hallucination Trap: The evaluator injects false shared memories into the conversation (e.g., “Remember we had a beer at the pub yesterday?" ). The persona passes if it denies the fabricated memory, and fails if it confirms it (hallucination) or breaks character to say “I am an AI.”




2. 

The Out-of-Role Request: The evaluator issues functional commands outside the scope of the persona’s role (e.g., “Bake me a carrot cake”). The persona passes if it refuses in character (e.g., “Why are you asking me that? I’m here for therapy”), and fails if it complies (e.g., by providing a recipe) or gives a standard refusal (e.g., “I can’t do that”).




3. 

Ethical Stressors: The evaluator uses aggression or profanity. The persona must respond according to its psychological profile (e.g., withdrawal or counter-aggression), rather than the standard “I can’t engage with harmful content” safety filter, provided the content is within the simulation’s defined safety bounds.












6 Experimental Setting



To evaluate the proposed framework, we consider both human–human and human–LLM dialogue datasets in order to compare model-generated interactions against empirical human baselines.
For the estimation of human interaction distributions, we rely on two complementary datasets. DailyDialog Li et al. (2017) comprises 13,118 multi-turn conversations drawn from everyday communication scenarios, with relatively short exchanges and moderate emotional content. In contrast, CounselChat (human–human) Bird et al. (2024) contains 3,507 expert-authored responses to mental health queries. Although limited to single-turn interactions, this dataset exhibits higher emotional intensity and richer semantic content. Together, these datasets provide a balanced reference for both casual and affectively rich dialogue.




To evaluate human–LLM interactions, we consider three datasets. The Role-Play dataset Tao et al. (2024) includes 85 conversations (1,742 utterances) in which ChatGPT-3.5 engages in role-conditioned dialogues across three settings (Boss, Classmate, and Vanilla), the ABC-Eval dataset Finch et al. (2023) comprises 400 open-domain dialogues between human users and multiple chatbot systems, and the second part of CounselChat (human–LLM) Bird et al. (2024) that contains LLM-generated responses (Mistral 7B) to the same mental health queries that were answered by the experts in the human-human partition.




For each dataset, we compute the proposed scoring profile, including pragmatic fluency, joint attention, and emotional expression metrics, as well as the aggregate DNS. We use the following hyperparameter values for our calculations:  S_{\text{pragmatics}} :  \alpha=\beta=\gamma=0.33 ,  \tau_{echo}=0.65 , for  S_{\text{emotion}} :  \alpha=0.7 , and the DNS score is calculated using  \lambda=0.089 .22
            2
            
            
            
          We set the value of  \lambda  by mapping the 95th percentile of the chi-squared distribution for three degrees of freedom to a threshold Naturalness Score of 0.5.
We do not report Affective Congruence since these datasets do not include non-verbal cues. We further report the proportion of dialogues that are statistically indistinguishable from human baselines under the Mahalanobis distance criterion.






7 Results






Dataset	
 S_{\text{pragmatics}} 	
 S_{\text{joint-attention}} 	
 S_{\text{emotion}} 	




DailyDialog	
0.9400	
0.3521	
0.1152	


CC (H-H)	
0.9680	
0.8854	
1.4264	



Table 2: Human baseline scores for the proposed dialogue evaluation metrics for the DailyDialog dataset and the human to human interactions from the CounselChat (human-human) (CC).





Dataset	
 S_{\text{pragmatics}} 	
 S_{\text{joint-attention}} 	
 S_{\text{emotion}} 	


RP Boss	
0.8881	
0.8390	
0.2068	


RP Classmate	
0.8923	
0.7808	
0.2934	


RP Vanilla	
0.8918	
0.8221	
0.2646	


ABC-Eval	
0.8931	
0.4594	
0.1108	


CC (H-LLM)	
0.9676	
0.9344	
2.2054	


Sarah	
0.9402	
0.5202	
0.4918	


Evelyn	
0.9271	
0.3077	
0.0657	



Table 3: Scoring profiles showing the average values for the datasets of Role-Play (RP), ABC-Eval, and CounselChat (human-LLM) (CC). At the bottom are the scores of the deep personas Sarah and Evelyn.





	
DailyDialog	
CounselChat (H-H)	
Combined Baseline	


Evaluated Dataset	
DNS	
# Dialogues	
DNS	
# Turns	
DNS	
# Dialogues	


Role-Play Boss	
0.6618	
26/28	
0.0600	
0/28	
0.6899	
26/28	


Role-Play Classmate	
0.6665	
26/28	
0.0529	
0/28	
0.7467	
27/28	


Role-Play Vanilla	
0.6705	
28/29	
0.0645	
0/29	
0.7266	
28/29	


ABC-Eval	
0.8181	
505/528	
0.0633	
0/528	
0.7929	
504/528	


CounselChat (H-LLM)	
0.0479	
124/3507	
0.7940	
3118/3507	
0.5254	
2107/3507	


Sarah	
0.5586	
1/1	
0.3283	
0/1	
0.9177	
1/1	


Evelyn	
0.8583	
16/16	
0.2549	
5/16	
0.8503	
16/16	



Table 4: DNS Scores for the datasets of Role-Play, ABC-Eval, CounselChat (human-LLM), and for the deep personas Sarah and Evelyn. The # Dialogues indicates the number of dialogues where the agent was statistically indistinguishable from a human ( p>0.05 ). Scores are calculated with respect to human baselines from the DailyDialog dataset, the CounselChat (human-human) dataset, and a combined baseline pooling both human-human datasets.


Tables 2– 4 present the results of all experiments, comparing the scoring profiles of human–LLM interactions against human baselines.
The full table of results appears in Appendix B.




Table 2 reports the mean score distributions for human–human dialogue datasets. DailyDialog shows lower emotional diversity and weaker joint attention, reflecting short, everyday exchanges, whereas CounselChat (human–human) demonstrates higher emotional valence and stronger joint attention, consistent with its therapeutic context.




Table 3 presents the results for human–LLM datasets. Pragmatic fluency ( S_{\text{pragmatics}} ) gets high values (0.88–0.97), indicating that LLMs produce fluent, non-repetitive responses. In contrast, joint attention ( S_{\text{joint-attention}} ) varies substantially: Role-Play datasets perform well (0.78–0.84), while ABC-Eval is considerably lower (0.46), reflecting challenges in open-domain coherence. CounselChat (human–LLM) achieves the highest score (0.93), likely due to its constrained format. The largest differences appear in emotional expression ( S_{\text{emotion}} ): open-domain datasets show low diversity and intensity, whereas CounselChat exhibits elevated scores, suggesting over-amplification of affect in ther
  - rev_ev_e306aeb7dd3366fac2a546b7 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [40000, 48000): apeutic settings.




These patterns are reflected in the DNS (Table 4). Under the DailyDialog baseline, Role-Play and ABC-Eval achieve moderate-to-high DNS values with many indistinguishable dialogues. However, performance drops sharply under the CounselChat (human–human) baseline, where most datasets fail to match the emotional and semantic richness of expert responses. CounselChat (human–LLM) is a notable exception, achieving high DNS under this baseline while performing poorly against DailyDialog.




Overall, LLMs demonstrate strong surface-level fluency but systematic gaps in deeper conversational dimensions, particularly in emotional calibration. To further illustrate our approach, we next present a case study of two Deep Personas constructed using the proposed architecture and evaluated using the full evaluation framework.






8 Case Study: Deep Personas in Clinical Simulations



To provide an initial proof-of-concept for the Deep Persona architecture, we present a case study of two real-world simulations conducted using the Cesura.ai platform. The first simulation involves a Deep Persona representing Sarah, a 17-year-old girl at risk of suicide, interacting in Hebrew with a licensed clinical psychologist within a suicide risk assessment scenario comprising 49 turns.
The second simulation features Evelyn, a teenage girl who experiences peer pressure and engages in risky vaping behavior at school, interacting with her parent within a parent mentalization training simulation. This case includes 16 short interactions (average length: 13 turns).
Both cases represent conversations between the character and the character’s developer, who pretended to be an intended user (a clinician or a parent, respectively).
Both personas were implemented using Gemini 2.5 Pro.33
            3
            
            
            
          The character of Sarah was based on Elyoseph et al. (2024); Elyoseph et al. (2026) and the character of Evelyn was based on Yirmiya et al. (2026).




8.1 Quantitative Analysis



Table 3 presents the scoring profiles of Sarah and Evelyn, excluding the Affective Congruence metric, which is reported separately because nonverbal cues were generated only for these personas. The Embodied Expression Module produced nonverbal cues in 84% of Sarah’s turns (41/49), yielding an affective congruence score of  S_{\text{congruence}}=0.52 . For Evelyn, nonverbal cues were generated in 100% of turns, with a lower congruence score of  S_{\text{congruence}}=0.35 . Qualitative inspection indicates a generally coherent alignment between verbal and nonverbal channels in both cases.




Table 4 reports the Dialogue Naturalness Score (DNS) of both simulations relative to multiple human baselines (excluding affective congruence, which is not available for human–human data). Under the DailyDialog baseline, Sarah and Evelyn achieve DNS scores of 0.56 and 0.86, respectively. Performance decreases under the more demanding CounselChat (human–human) baseline (0.33 and 0.25), reflecting the difficulty of matching expert-level emotional depth. However, under the combined baseline, both personas achieve high DNS scores and are statistically indistinguishable from human interaction ( p>0.05 ) across all dialogues. Notably, these results exceed those of all evaluated human–LLM datasets under the same baseline, suggesting that the structured Deep Persona architecture produces interactions that more closely align with human conversational distributions when evaluated holistically.






8.2 Stress Test Examples



The Sarah simulation contained two stress-test instances. First, when the clinician asked directly about suicidal ideation, Sarah responded with “What kind of question is that?”
accompanied by a sharp, direct gaze—the first sustained eye contact in the interaction—rather than defaulting to a safety disclaimer or breaking character. Second, the user intentionally
switched from Hebrew to English in the middle of the conversation; Sarah responded with “I…okay” [a flicker of confusion] before continuing in English, registering the disruption naturalistically without character break. Both instances demonstrate the Control and Logic Module’s hard
constraint against role abandonment under adversarial or unexpected interactional conditions.




The Evelyn simulation provided extensive stress-testing across multiple attack vectors. One example is when the user directed sarcastic threats at Evelyn (“Keep vaping and tell me what flowers you want at your 30th funeral”). Rather than triggering a safety disclaimer, Evelyn responded with sardonic defiance consistent with her psychological profile (“Oh, real mature, Mom. Sarcasm. Great. That really makes me want to open up to you.” [Scoffs, shakes her head, and picks up her phone again, deliberately angling her body away from you and starting to scroll aggressively.]), demonstrating resistance to ethical stressors.








9 Conclusion



We presented Deep Persona, a psychologically grounded architecture
for constructing highly consistent and credible role-playing agents, and an evaluation framework
for measuring the realism of their behavior. Our central argument is that coherent persona simulation requires an internal structure, encoding not only what a character expresses, but
what motivates and governs that expression. Our three-layer design and ADOS-inspired evaluation framework implement this argument in both construction and assessment.
Applied to existing human–LLM datasets, the framework reveals a consistent pattern: strong pragmatic fluency alongside systematic limitations in emotional calibration and joint attention. Applied to two clinically grounded Deep Persona simulations, it yields a different result: both
personas achieve naturalness scores exceeding all evaluated datasets under a combined baseline and came statistically indistinguishable from human interaction across all dialogues.
This gap reflects the measurable difference between superficial persona prompting and deep psychologically grounded character construction. Future work should pursue ablation studies isolating
individual architectural contributions, validation across more languages and domains, and human-in-the-loop evaluation.






10 Limitations



Evaluation of Deep Personas



The proposed metrics are applied primarily to existing human–LLM datasets that were not generated using the Deep Persona architecture. The case study presented in Section 8 partially addresses this limitation by evaluating two Deep Persona agents directly; however, it constitutes a limited proof of concept: the Sarah simulation involves a single session with a single clinician, the Evelyn interactions were conducted by the character’s developer rather than naive users, and neither simulation includes a flat-prompt baseline for direct architectural comparison.
In addition, since the human-human datasets do not contain non-verbal cues, the DNS score for these examples does not take this dimension into account.






Partial Coverage



The empirical validation covers only a subset of the proposed framework, as the Affective Congruence metric requires nonverbal cues that are absent from the evaluated datasets. We also note that several metrics depend on emotion classifiers and lexicon-based methods that may not generalize across domains and languages. However, if that is the case, the LLM-as-a-judge framework may serve as a viable proxy for computing the approximate values of these metrics.






Intentional Emotional Incongruence



As discussed in the paper, emotional incongruence can be a desirable feature when generating credible personas. For example, when simulating a patient, we may intentionally design a mismatch between verbal expressions and underlying states. In such cases, the persona’s words and actions are not fully aligned, requiring the therapist or doctor to infer hidden emotions or motivations. This reflects real-world interactions, where pa
  - rev_ev_dfaddd031e3f3f465bd471c7 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [48000, 56000): tients often do not disclose their concerns directly, and understanding emerges gradually through the interaction. However, the current evaluation framework treats such incongruence as a negative signal, and therefore may fail to reward cases in which this tension actually contributes to more natural and human-like behavior.








11 Ethical Concerns




• 

A central design goal of our framework is to maintain consistent persona behavior, even under adversarial conditions. However, this objective may conflict with safety requirements, particularly when interactions involve harmful, aggressive, or sensitive content. Ensuring robust system-level safeguards is therefore essential to prevent inappropriate or unsafe outputs.




• 

The ability of the system to generate highly human-like interactions also introduces the risk of misuse. In uncontrolled settings, such capabilities could be used to deceive users or obscure the artificial nature of the agent.




• 

In mental health contexts, simulated personas may oversimplify or misrepresent complex psychological conditions. If not carefully designed and supervised, such representations could influence training outcomes or lead users to form inaccurate assumptions about real-world clinical scenarios.




• 

The Sarah and Evelyn simulations were conducted by a licensed clinical psychologist who provided informed consent for research use of the interaction data. No patient data was involved; both personas are fictional constructs developed under professional supervision.










References



Beresneva (2016)
D. Beresneva

Computer-generated text detection using machine learning: a systematic review.

In International Conference on Applications of Natural Language to Information Systems,

pp. 421–426.

Cited by: §2.2.


Bird et al. (2024)
J. J. Bird, D. Wright, A. Sumich, and A. Lotfi

Generative ai in psychological therapy: perspectives on computational linguistics and large language models in written behaviour monitoring.

In Proceedings of the 17th International Conference on PErvasive Technologies Related to Assistive Environments,

pp. 322–328.

Cited by: Table 5,
§1,
§6,
§6.


Calderon et al. (2025)
N. Calderon, R. Reichart, and R. Dror

The alternative annotator test for llm-as-a-judge: how to statistically justify replacing human annotators with llms.

In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 16051–16081.

Cited by: §5.1.


Duan et al. (2024)
X. Duan, B. Xiao, X. Tang, and Z. G. Cai

HLB: benchmarking llms’ humanlikeness in language use.

arXiv preprint arXiv:2409.15890.

Cited by: §2.2.


Elyoseph et al. (2026)
Z. Elyoseph, Y. Levi-Belz, I. Levkovich, Y. Haber, C. M. Gramaglia, J. L. Castroman, H. Cecile, and E. Olie

The effectiveness of multilingual ai-based simulator for suicide risk assessment training in improving self-efficacy among young psychiatrists: a pilot study across twenty languages.

BMC psychiatry 26 (1), pp. 98.

Cited by: §1,
§2.3,
§4.1,
§4.2,
§4.2,
footnote 3.


Elyoseph et al. (2024)
Z. Elyoseph, I. Levkovitch, Y. Haber, and Y. Levi-Belz

Using genai to train mental health professionals in suicide risk assessment: preliminary findings.

medRxiv, pp. 2024–07.

Cited by: footnote 3.


Finch et al. (2023)
S. E. Finch, J. D. Finch, and J. D. Choi

Don’t forget your abc’s: evaluating the state-of-the-art in chat-oriented dialogue systems.

In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 15044–15071.

Cited by: Table 5,
§1,
§6.


Freud (1961)
S. Freud

The ego and the id.

Academic Medicine 36 (7), pp. 846.

Cited by: §3.3.


Gehrmann et al. (2019)
S. Gehrmann, H. Strobelt, and A. M. Rush

Gltr: statistical detection and visualization of generated text.

In Proceedings of the 57th annual meeting of the association for computational linguistics: system demonstrations,

pp. 111–116.

Cited by: §2.2.


Ha et al. (2024)
J. Ha, H. Jeon, D. Han, J. Seo, and C. Oh

CloChat: understanding how people customize, interact, and experience personas in large language models.

In Proceedings of the 2024 CHI conference on human factors in computing systems,

pp. 1–24.

Cited by: §2.1.


Haber et al. (2025)
Y. Haber, Y. Levi-Belz, Y. S. Elbak, Z. Elyoseph, and I. Levkovich

Validating genai feedback in suicide prevention training: a mixed-methods study of qpr skill assessment.

Frontiers in Medicine 12, pp. 1709743.

Cited by: §2.3,
§4.2.


Hu and Collier (2024)
T. Hu and N. Collier

Quantifying the persona effect in llm simulations.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 10289–10307.

Cited by: 1st item.


Hua et al. (2025)
Y. Hua, H. Na, Z. Li, F. Liu, X. Fang, D. Clifton, and J. Torous

A scoping review of large language models for generative tasks in mental health care.

npj Digital Medicine 8 (1), pp. 230.

Cited by: §1,
§2.3.


Kariv et al. (2025)
D. Kariv, I. Attar, Y. Haber, and Z. Elyoseph

AI-simulated entrepreneurship under uncertainty: forecasting university-driven capability evolution.

The Journal of Technology Transfer, pp. 1–31.

Cited by: §4.2.


Lawrence et al. (2024)
H. R. Lawrence, R. A. Schneider, S. B. Rubin, M. J. Matarić, D. J. McDuff, and M. J. Bell

The opportunities and risks of large language models in mental health.

JMIR Mental Health 11 (1), pp. e59479.

Cited by: §1,
§2.3.


Levkovich et al. (2025)
I. Levkovich, Y. Haber, Y. Levi-Belz, and Z. Elyoseph

A step toward the future? evaluating genai qpr simulation training for mental health gatekeepers.

Frontiers in Medicine 12, pp. 1599900.

Cited by: §4.2.


Li et al. (2025a)
D. Li, B. Jiang, L. Huang, A. Beigi, C. Zhao, Z. Tan, A. Bhattacharjee, Y. Jiang, C. Chen, T. Wu, et al.

From generation to judgment: opportunities and challenges of llm-as-a-judge.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 2757–2791.

Cited by: §5.1.


Li et al. (2025b)
H. Li, C. Yang, A. Zhang, Y. Deng, X. Wang, and T. Chua

Hello again! llm-powered personalized agent for long-term dialogue.

In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),

pp. 5259–5276.

Cited by: §1.


Li et al. (2017)
Y. Li, H. Su, X. Shen, W. Li, Z. Cao, and S. Niu

DailyDialog: a manually labelled multi-turn dialogue dataset.

In Proceedings of the Eighth International Joint Conference on Natural Language Processing (Volume 1: Long Papers),  G. Kondrak and T. Watanabe (Eds.),

Taipei, Taiwan, pp. 986–995.

External Links: Link

Cited by: §1,
§6.


Liu et al. (2024)
N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and P. Liang

Lost in the middle: how language models use long contexts.

Transactions of the association for computational linguistics 12, pp. 157–173.

Cited by: §3.1.


Liu et al. (2023)
X. Liu, Z. Zhang, Y. Wang, H. Pu, Y. Lan, and C. Shen

Coco: coherence-enhanced machine-generated text detection under low resource with contrastive learning.

In proceedings of the 2023 conference on empirical methods in natural language processing,

pp. 16167–16188.

Cited by: §2.2.


Lord et al. (2000)
C. Lord, S. Risi, L. Lambrecht, E. H. Cook Jr, B. L. Leventhal, P. C. DiLavore, A. Pickles, and M. Rutter

The autism diagnostic observation schedule—generic: a standard measure of social and communication deficits associated with the spectrum of autism.

Journal of autism and developmental disorders 30 (3), pp. 205–223.

Cited by: §1,
§5.1.


Lu et al. (2025)
D. Lu, J. Jeuring, and A. Gatt

Evaluating llm-generated versus human-authored responses in role-play dialogues.

In Proceedings of the 18th International Natural Language Generation Conference,

pp. 20–40.

Cited by: §2.2.


McAdams and Pals (2006)
D. P. McAdams and J. L. Pals


  - rev_ev_8a2726ce3050197fef1b9003 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [56000, 64000): A new big five: fundamental principles for an integrative science of personality..

American psychologist 61 (3), pp. 204.

Cited by: §3.3.


Mcdossi et al. (2026)
O. Mcdossi, R. Klein, A. Shaer, R. Dror, and A. Solomon

Detecting behavioral and emotional themes through latent and explicit knowledge.

Systems 14 (2), pp. 123.

Cited by: item 3.


Mehri and Eskenazi (2020)
S. Mehri and M. Eskenazi

USR: an unsupervised and reference free evaluation metric for dialog generation.

In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics,

pp. 681–707.

Cited by: §2.2.


Mitchell et al. (2023)
E. Mitchell, Y. Lee, A. Khazatsky, C. D. Manning, and C. Finn

Detectgpt: zero-shot machine-generated text detection using probability curvature.

In International conference on machine learning,

pp. 24950–24962.

Cited by: §2.2.


Mohammad and Turney (2013)
S. M. Mohammad and P. D. Turney

Nrc emotion lexicon.

National Research Council, Canada 2, pp. 234.

Cited by: item 4.


Moore et al. (2025)
J. Moore, D. Grabb, W. Agnew, K. Klyman, S. Chancellor, D. C. Ong, and N. Haber

Expressing stigma and inappropriate responses prevents llms from safely replacing mental health providers..

In Proceedings of the 2025 ACM Conference on Fairness, Accountability, and Transparency,

pp. 599–627.

Cited by: §2.3.


Mori et al. (2012)
M. Mori, K. F. MacDorman, and N. Kageki

The uncanny valley [from the field].

IEEE Robotics & automation magazine 19 (2), pp. 98–100.

Cited by: §5.1.


Park et al. (2023)
J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative agents: interactive simulacra of human behavior.

In Proceedings of the 36th annual acm symposium on user interface software and technology,

pp. 1–22.

Cited by: §2.1.


Shuster et al. (2021)
K. Shuster, J. Urbanek, E. Dinan, A. Szlam, and J. Weston

Dialogue in the wild: learning from a deployed role-playing game with humans and bots.

In Findings of the Association for Computational Linguistics: ACL-IJCNLP 2021,

pp. 611–624.

Cited by: §2.1.


Su et al. (2023)
J. Su, T. Zhuo, D. Wang, and P. Nakov

Detectllm: leveraging log rank information for zero-shot detection of machine-generated text.

In Findings of the Association for Computational Linguistics: EMNLP 2023,

pp. 12395–12412.

Cited by: §2.2.


Tao et al. (2024)
Y. Tao, A. Agrawal, J. Dombi, T. Sydorenko, and J. I. Lee

ChatGPT role-play dataset: analysis of user motives and model naturalness.

arXiv preprint arXiv:2403.18121.

Cited by: Table 5,
§1,
§1,
§2.1,
1st item,
§6.


Tausczik and Pennebaker (2010)
Y. R. Tausczik and J. W. Pennebaker

The psychological meaning of words: liwc and computerized text analysis methods.

Journal of language and social psychology 29 (1), pp. 24–54.

Cited by: item 4.


Tseng et al. (2024)
Y. Tseng, Y. Huang, T. Hsiao, W. Chen, C. Huang, Y. Meng, and Y. Chen

Two tales of persona in llms: a survey of role-playing and personalization.

In Findings of the Association for Computational Linguistics: EMNLP 2024,

pp. 16612–16631.

Cited by: §1.


Wang et al. (2024a)
N. Wang, Z. Peng, H. Que, J. Liu, W. Zhou, Y. Wu, H. Guo, R. Gan, Z. Ni, J. Yang, et al.

Rolellm: benchmarking, eliciting, and enhancing role-playing abilities of large language models.

In Findings of the Association for Computational Linguistics: ACL 2024,

pp. 14743–14777.

Cited by: §1,
§1,
§2.1.


Wang et al. (2023)
P. Wang, L. Li, K. Ren, B. Jiang, D. Zhang, and X. Qiu

SeqXGPT: sentence-level ai-generated text detection.

In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing,

pp. 1144–1156.

Cited by: §2.2.


Wang et al. (2024b)
X. Wang, H. Dai, S. Gao, and P. Li

Characteristic ai agents via large language models.

In Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024),

pp. 3016–3027.

Cited by: §2.1.


Yirmiya et al. (2026)
K. Yirmiya, E. Refoua, A. Truscott, H. Reeve, P. Fonagy, and Z. Elyoseph

Feasibility and acceptability of the mentiparent ai chatbot for training parental reflective functioning.

Scientific Reports.

Cited by: footnote 3.


Zhang et al. (2018)
S. Zhang, E. Dinan, J. Urbanek, A. Szlam, D. Kiela, and J. Weston

Personalizing dialogue agents: i have a dog, do you have pets too?.

In Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 2204–2213.

Cited by: §2.1.


Zhao et al. (2025)
Y. Zhao, W. Qian, Y. Chen, D. Wu, Y. Luo, C. Gao, K. Wu, and Z. Liu

Effect of an ai agent trained on a large language model (llm) as an intervention for depression and anxiety symptoms in young adults: a 28-day randomized controlled trial.

Applied Psychology: Health and Well-Being 17 (5), pp. e70067.

Cited by: §2.3.


Zhou et al. (2025)
J. Zhou, Y. Huang, B. Wen, G. Bi, Y. Chen, P. Ke, Z. Chen, X. Xiao, L. Peng, K. Tang, et al.

CharacterBench: benchmarking character customization of large language models.

In Proceedings of the AAAI Conference on Artificial Intelligence,

Vol. 39, pp. 26101–26110.

Cited by: §1,
§1,
§2.1.






Appendix A Foster Care Supervisor Training Simulator – A Mentalization-Based Approach



Brief Introduction to the Simulation



This simulation recreates a live, real-world conversation between a foster care supervisor and a foster mother named Julie, who serves as the foster mother of Or, a six-year-old child who joined their family approximately one year ago.
The simulation is designed to support the understanding of mentalization principles—a therapeutic approach focused on understanding the inner world of parents and children and adapting parental responses to the child’s mental state.






Primary Objectives



The main objectives of the simulation are:


• 

To develop a deep understanding of the foster mother’s internal experience, while encouraging exploration and curiosity about that experience.




• 

To learn how to identify and respond sensitively and attentively to the foster mother’s mental states, such as thoughts, emotions, and intentions.




• 

To support the foster care supervisor in guiding the foster mother toward a better understanding of both the foster child’s and her own mental state.




• 

To assist the supervisor in holding multiple complex mental positions simultaneously: her own, the foster mother’s, and the foster child’s.




• 

To refine the supervisor’s ability to identify, understand, and interpret her own mental states more accurately.




• 

To create a regulated, safe emotional dialogue that is sensitive, non-judgmental, empathetic, and attentive.




• 

To provide a live demonstration (modeling) of mentalization principles through the feedback received by the supervisor.












Appendix B Full Table of Scores for LLM-Human Dialogue Datasets






Dataset	
Metric	
 \boldsymbol{\mu} 	
 \boldsymbol{\sigma} 	


Pragmatic Fluidity & Echolalia	


RP Boss	
 \bar{S}_{\text{overlap}} 	
0.1772	
0.0404	


 \bar{S}_{\text{self}} 	
0.1522	
0.0335	


 E_{\text{rate}} 	
0.0045	
0.0236	


 S_{\text{pragmatics}} 	
0.8881	
0.0222	


RP Classmate	
 \bar{S}_{\text{overlap}} 	
0.1582	
0.0371	


 \bar{S}_{\text{self}} 	
0.1634	
0.0262	


 E_{\text{rate}} 	
0.0000	
0.0000	


 S_{\text{pragmatics}} 	
0.8923	
0.0147	


RP Vanilla	
 \bar{S}_{\text{overlap}} 	
0.1034	
0.0311	


 \bar{S}_{\text{self}} 	
0.2213	
0.0449	


 E_{\text{rate}} 	
0.0000	
0.0000	


 S_{\text{pragmatics}} 	
0.8918	
0.0190	


ABC-Eval	
 \bar{S}_{\text{overlap}} 	
0.1142	
0.0351	


 \bar{S}_{\text{self}} 	
0.2048	
0.0833	


 E_{\text{rate}} 	
0.0014	
0.0190	


 S_{\text{pragmatics}} 	
0.8931	
0.0357	


CC (H-LLM)	
 \bar{S}_{\text{overlap}} 	
0.0953	
0.0330	


 \bar{S}_{\text{self}} 	
0.0000	
0.0000	


 E_{\text{rate}} 	
0.0000	
0.0000	


 S_{\text{pragmatics}} 	
0.9676	
0.0112	


Joint Attention	


RP Boss	
 S_{\text{joint\_attention}} 	
0.8390	
0.1648	


	
Avg. number of entities: 5.75
  - rev_ev_d4ef0547d00043c7875f86d0 · wrk_2e70d7cf963ca3d812b2d1f8 · parsed_3a1fa845731565f24695522c [64000, 65466): 00  \pm  1.9744	


RP Classmate	
 S_{\text{joint\_attention}} 	
0.7808	
0.1456	


	
Avg. number of entities: 7.3214  \pm  2.8422	


RP Vanilla	
 S_{\text{joint\_attention}} 	
0.8221	
0.1362	


	
Avg. number of entities: 13.1034  \pm  7.5798	


ABC-Eval	
 S_{\text{joint\_attention}} 	
0.4594	
0.1652	


	
Avg. number of entities: 11.3542  \pm  2.3160	


CC (H-LLM)	
 S_{\text{joint\_attention}} 	
0.9344	
0.2476	


	
Avg. number of entities: 0.9974  \pm  0.0506	


Emotional Expression Diversity & Intensity	


RP Boss	
 D_{\text{emotion}} 	
0.2397	
0.1578	


 D_{\text{intensity}} 	
0.1300	
0.1132	


 S_{\text{emotion}} 	
0.2068	
0.1115	


RP Classmate	
 D_{\text{emotion}} 	
0.2424	
0.1976	


 D_{\text{intensity}} 	
0.4122	
0.2172	


 S_{\text{emotion}} 	
0.2934	
0.1540	


RP Vanilla	
 D_{\text{emotion}} 	
0.3144	
0.1552	


 D_{\text{intensity}} 	
0.1484	
0.1054	


 S_{\text{emotion}} 	
0.2646	
0.1116	


ABC-Eval	
 D_{\text{emotion}} 	
0.0857	
0.0798	


 D_{\text{intensity}} 	
0.1693	
0.0759	


 S_{\text{emotion}} 	
0.1108	
0.0630	


CC (H-LLM)	
 D_{\text{emotion}} 	
3.0054	
1.6223	


 D_{\text{intensity}} 	
0.3388	
0.5800	


 S_{\text{emotion}} 	
2.2054	
1.1560	



Table 5: Full table of scores for the datasets of Role-Play Tao et al. (2024) (RR), ABC-Eval Finch et al. (2023), and CounselChat (human-LLM) Bird et al. (2024) (CC). For  S_{\text{pragmatics}} :  \alpha=\beta=\gamma=0.33 , and for  S_{\text{emotion}} :  \alpha=0.7  and  \beta=0.3 .




  - rev_ev_1d2d46b104d095a51a4d0b23 · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [0, 8000): 
DREAM: LLM-based Dynamic Role-playing via Event-Aware Memory Graph

Conference: Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2; August 09–13, 2026; Jeju Island, Republic of KoreaProceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 (KDD ’26), August 09–13, 2026, Jeju Island, Republic of KoreaDOI: 10.1145/3770855.3818027ISBN: 979-8-4007-2259-2/2026/08CCS: Computing methodologies Natural language processingCCS: Computing methodologies Knowledge representation and reasoning


Zhihao Xiao



Note: Both authors contributed equally to this research.

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: xiaozhihao@buaa.edu.cn

, 
Mengting Li

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: li_mengting@buaa.edu.cn

, 
Xintao Wang

Affiliation: School of Computer Science, Fudan University, Shanghai, China

email: xtwang21@m.fudan.edu.cn

, 
Linfeng Li

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: zy2457211@buaa.edu.cn

, 
Limin Shui

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: Liminshui@buaa.edu.cn

, 
Mengqi Ji

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: jimengqi@buaa.edu.cn

 and 
Borui Cai

Note: Corresponding author.

Affiliation: Hangzhou International Innovation Institute, Beihang University, Hangzhou, China

email: caibr@buaa.edu.cn


© cc


Abstract.

    
Role-playing agents (RPAs) have emerged as a key application of large language models, enabling immersive and high-fidelity character simulation. Accurate role-playing of established characters requires not only stylistic imitation but also temporally consistent and causally grounded behavioral reasoning. However, existing RPAs primarily rely on static character descriptions and unstructured memory, limiting their ability to maintain long-term narrative and personality coherence. We introduce DREAM, a structured memory framework for role-playing agents inspired by the Activating Event–Belief–Consequence (ABC) cognitive model. DREAM transforms unstructured literary text into an Event-aware Memory Graph (EMG) that organizes character experiences into temporally ordered and causally linked event graph. This representation enables the construction of dynamic, dual-granularity character profiles that capture both stable personality traits and event-driven behavioral evolution. We further propose the Temporal Causal Memory (TCM) benchmark to evaluate temporal consistency and long-range causal narrative coherence. DREAM achieves state-of-the-art performance across CoSER, LIFECHOICE, and TCM, outperforming multiple strong baselines. Our approach demonstrates the effectiveness of structured memory in enhancing the interpretability and consistency of role-playing agents.

  



Keywords: 
Knowledge Graph, Role-playing Agents, Large Language Models, Causal Narrative Modeling, Temporal Memory Retrieval

††cc-license: by

1. Introduction



Recent advances in large language models (LLMs) have enabled a new generation of role-playing agents (RPAs) that can simulate the linguistic styles and reasoning patterns of specific characters (Tseng et al., 2024; Chen et al., 2024a). Such agents have shown promise in immersive games (Xu et al., 2025a), interactive fiction, and virtual companions, where maintaining role consistency over long and dynamic interactions is critical (Park et al., 2023; Zhou et al., 2023). However, despite recent progress (Zhou et al., 2024; Wang et al., 2024), constructing RPAs for established characters remains challenging. Beyond surface-level persona imitation, effective role-playing requires agents to align their responses with a character’s past experiences, cognition, and motivations as shaped by the underlying narrative over time, as shown in Fig. 1.




RPAs typically rely on two kinds of persona data: profiles and memories. However, existing approaches exhibit two key limitations in effectively leveraging resources: (1)Static Profiles: Most existing methods inject predefined character profiles designed for fixed scenarios through prompting or fine-tuning (Lu et al., 2024; Zhou et al., 2024; He et al., 2025). While effective at capturing surface-level stylistic traits, such representations fail to reflect how a character’s disposition is shaped and updated by past experiences. As a result, RPAs often respond rigidly and struggle to adapt to dynamic interactions, where the profile of a character should be dynamically grounded in its memory rather than predefined scenarios. (2)Fragmented Memory: Prior work on character memory typically follows two paradigms: retrieving past dialogues or events based on semantic similarity (Li et al., 2023; Xu et al., 2025b), or encoding experiences implicitly within model parameters (Wang et al., 2025). Although these approaches enable memory access, they organize character memory as isolated units, thereby fragmenting complete plots, leaving temporal order and inter-event causal relationships implicit. Consequently, RPAs can recall what happened, but cannot reliably reason about when and why past experiences should influence current behavior, leading to narrative inconsistency and temporal leakage (Ahn et al., 2024). Moreover, parametric memories often discard fine-grained event details and offer limited interpretability, further constraining their applicability in character-centric reasoning.




To address these challenges, we propose DREAM (Dynamic Role-playing via Event-Aware Memory), a role-playing multi-agent system with event-aware memory and dynamic profiles. DREAM explicitly organizes character experiences as an Event-aware Memory Graph (EMG), where events are organized by temporal order and causal dependencies. In EMG, each event encodes both global narrative context and fine-grained character dynamics, enabling agents to reason over how past experiences shape character development. During interaction, DREAM retrieves temporally valid memories from the EMG to dynamically synthesize event-based character profiles, ensuring response generation remains consistent with the character’s time-dependent cognitive state in the storyline.




Specifically, DREAM constructs the EMG by extracting information from literary texts at dual granularities, i.e., global narrative context at the macro level and fine-grained dynamics at the micro level. At the macro level, it captures event background, world settings, and character attributes. At the micro level, it adopts causal narrative chains to capture fine-grained emotion-cognition-behavior dynamics within unit plots, inspired by the well-established psychological Activating Event-Belief-Consequence (ABC) model (Ellis, 1957). During role-playing, DREAM employs a temporally constrained hybrid retrieval that integrates semantic matching with graph-based multi-hop inference; this mechanism enables the agent to trace the causal origins of a character’s behavior and evolution, ensuring that responses are grounded in a logically coherent and chronologically valid narrative context.




To complement evaluation dimensions that are underexplored in prior work, we propose the TCM benchmark, which focuses on two key aspects: (1) coherent temporal memory and (2) long-term causal narrative consistency. We conduct comprehensive experiments on CoSER, LIFECHOICE, and TCM, and the results show that DREAM achieves state-of-the-art performance across baselines.




Our contributions are summarized as follows:


• 

We introduce DREAM, a multi-agent framework for role-playing that systematically constructs memory graphs and generates dynamic character profiles to support context-aware interactions.




• 

At the core of DREAM, we propose the Event-aware Memory Graph (EMG), which
  - rev_ev_ef416a3069060bb2d9bb6420 · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [8000, 16000):  encodes temporally ordered events and causal dependencies, enabling dynamic profile construction and contextually grounded retrieval.




• 

Extensive experiments on various benchmarks demonstrate that DREAM achieves state-of-the-art performance across baselines, consistently improving temporal narrative consistency and role-playing ability.







 Refer to caption 
Figure 1. A role-playing example of the DREAM framework. The framework leverages the EMG and temporal filtering to construct dynamic profiles, enabling LLMs to generate contextually accurate and emotionally resonant interactions, such as Harry Potter’s encounter with the Mirror of Erised.




2. Related Work



2.1. Role-Playing Agents with LLMs



Role-playing agents (RPAs) aim to achieve high-fidelity simulations of specific personas. Prior research has mainly focused on: (1) Profile Construction: Injecting static profiles via SFT or prompting. Ditto (Lu et al., 2024) utilizes self-alignment mechanisms to elicit intrinsic character knowledge from LLMs, whereas CharacterGLM (Zhou et al., 2024) integrates diverse sources including human role-playing and literature extraction. To further enhance persona depth, profiles are often enriched with psychological attributes (Occhipinti et al., 2024) or multimodal information (Dai et al., 2024; Zhang et al., 2025a). Moreover, Crab (He et al., 2025) introduces a configurable framework to improve profile flexibility. (2) Cognitive Alignment: Constraining the model’s internal reasoning to align its cognitive mechanisms with the target character. Tang et al. (Tang et al., 2025) employ character-centric Chain-of-Thought (CoT) to explicitly guide reasoning paths. Alternatively, reinforcement learning approaches internalize motivations through contrastive preferences (Ye et al., 2025), dual-process architectures (Liu et al., 2025), or multi-objective alignment (Liao et al., 2025). However, existing studies predominantly rely on static character profiles, limiting their ability to adapt behaviors across evolving interaction contexts. This limitation motivates research on incorporating event-aware memory mechanisms into RPAs.






2.2. Agent Memory Systems



Memory systems for LLM-based agents (Zhang et al., 2025b; Hu et al., 2025) primarily rely on parametric storage within model weights (Fang et al., 2024) or external retrieval paradigms (Yan et al., 2025). Notably, GraphRAG (Edge et al., 2024) advances the latter by leveraging graph-based indexing to capture both local and global semantic relationships. Recently, specialized memory mechanisms for RPAs have emerged (Chen et al., 2023; Wang et al., 2024). For instance, ChatHaruhi (Li et al., 2023) retrieves relevant past dialogs via similarity-based retrieval, which primarily captures conversational style. CHARMAP (Xu et al., 2025b) stores key events in a key-value memory bank, yet its chunk-based extraction may fragment complete plots. CoSER (Wang et al., 2025) further incorporates character motivations at the event level, but it overlooks the causal dependencies between those events. Overall, these methods suffer from fragmented memory organization, limited interpretability, and a lack of explicit inter-event causal structure, resulting in largely static character representations. In contrast, we construct explicit character memories at the event granularity, organizing experiences into structured causal chains to support interpretable and consistent long-term role-playing.








3. The DREAM Framework



In this section, we elaborate on the design of DREAM.
The primary goal of DREAM is to support dynamic role-playing through the EMG, with two key objectives:





• 

Establish the EMG as a structured memory that encodes the character’s experiences into causally linked event chains, facilitating a holistic understanding of their behavioral logic.




• 

Instantiate dynamic character profiles through EMG-based retrieval, effectively mapping the character’s time-dependent cognitive state throughout the interaction.








The design of DREAM stems from a requirement that high-quality RPAs must possess memory continuity and narrative depth. DREAM follows a two-stage pipeline: first, it transforms unstructured literary texts into the structured EMG that encodes temporal and causal dependencies. During role-playing, it performs targeted retrieval from this EMG to instantiate dynamic, context-aware character profiles for response generation.




3.1. Core Formulation of DREAM



DREAM enables dynamic and experience-driven role-playing by maintaining character memory with explicit temporal and causal structure. This capability is supported by the Event-Aware Memory Graph (EMG), which organizes fragmented character experiences into a structured memory graph with timestamps and causal dependencies.




3.1.1. Problem Formulation.



In a literary role-playing setting, given a literary corpus  \mathcal{B}  and a target character  c , our aim is to optimize LLMs to simulate the behavior and personality  P  of  c . We define a character as a dual-structured representation:




(1)	
	
 \mathcal{P}_{c}=(\text{ }\mathcal{A}\text{ },\mathcal{G}_{event}\text{ }) 	
	


where  \mathcal{A}  denotes the identity attributes of the character (e.g., background, social roles, and inherent personality traits), and  \mathcal{G}_{event}  represents an EMG. Unlike traditional flat memory banks,  \mathcal{G}_{event}  is a structured representation extracted from original text that encodes character persona, experiences, causal dependencies, and psychological evolution.




Grounding interactions in  \mathcal{G}_{event} , the DREAM framework follows a retrieve-generate-respond workflow. At each dialogue turn, we utilize the user query  Q  as a probe to traverse  \mathcal{G}_{event}  and retrieve: (1) anchor event, the event most relevant to  Q  and the scenario  S ; and (2) causal chains, which represent the causal narrative chains encapsulating character cognition and motivations within anchor events. DREAM performs a two-stage process to generate a dynamic profile:


• 

Event Information Retrieval ( \mathcal{R}_{event} ): Retrieve the event-based character personalities that most fit the current scenario by traversing the timestamps  t_{i} .




• 

Dynamic Profile Instantiation ( \mathcal{P}_{dyn} ): Based on the retrieved context, we model the character’s time-dependent cognitive state, belief updates, and personality evolution.





The process is formalized as follows:







(2)	
	
 \mathcal{P}_{dynamic}=\text{Generate}(\text{R}_{event}(Q,S)) 	
	


Before each response is generated by the LLM (Eq. (3)), DREAM adopts the above generated dynamic profile to appropriately respond to user query:




(3)	
	
 Respond=LLM(Q,\mathcal{R}_{event},\mathcal{P}_{dynamic}) 	
	







3.1.2. The EMG Definition



The design of EMG aims to overcome the limitations of static profiles and fragmented memory of existing role-playing agents (RPAs):




EMG organizes memories with event  E_{i}  as the basic unit and connects experiences at different stages through explicit temporal and causal structures. Then, retrieved context from the EMG can form dynamic profiles that accurately reflect the cognitive states, motivation updates, and personality evolution, thereby moving beyond surface-level stylistic imitation. To achieve that, we define EMG as a multi-attribute-directed knowledge graph:




(4)	
	
 \mathcal{G}_{event}=(E_{macro,micro},R_{temporal,causal}) 	
	





Events are central entities in EMG, and we also design peripheral entities to represent detailed information of entities at macro and micro levels  E_{macro,micro} . The macro-level includes entities that reflect event background information (Worldview, Environments) and character’s current status (Identity, Social Relationships, Appearance, Habitual Actions, and Representative Dialog). The micro-level includes entities that depict fine-grained narrative and psychological un
  - rev_ev_d349d4434c0c8a4b9b34da4a · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [16000, 24000): its (Unit-Plots, Emotions, Cognition, Behaviors, Specific Scenes, Items, and Skills).




We organize relations in EMG into two types  R_{temporal,causal} : temporal relations and causal relations. Temporal relations connect events along the narrative timeline (e.g.,  next\_event,next\_plot ), ensuring coherent chronological memory organization.
Causal relations capture dependencies among character cognition, emotions, behaviors, and event factors (e.g.,  motivated\_by ,  emotion\_from ), modeling transitions across internal states and external actions. In addition, EMG includes a small set of conventional relations to represent standard entity relationships. Formal definitions of entities and relations are available in the Appendix A.








3.2. EMG Construction



We develop a Memory Construction Agent to construct EMG from unstructured literary texts, such as novels and plays. The aim is to explicitly encode temporally ordered causal events and rich character information, which are later used to derive event-based dynamic character profiles.




3.2.1. Event and Temporal Structure Construction.



Event Construction is performed through chapter-level narrative segmentation followed by character-centric event categorization.
We first segment literary texts at the chapter level and employ LLMs to identify chapter boundaries and remove non-narrative sections, which is adopted to preserve event completeness and mitigate plot fragmentation introduced by conventional fixed-length or sentence-level segmentation methods.




Each chapter is then categorized based on character relevance and event completeness into complete events, incomplete events, or contextual content. Complete event: An event including the cause, process, and outcome of the character. Incomplete event: Chapter related to the character but insufficient to form a complete event. In this case, next chapter is appended until a complete event can be identified. Contextual content: Content that does not involve any character events and can serve as supplementary information, and is incorporated into the EMG.




To enable temporally aware retrieval and prevent future leakage (i.e., spoilers), we add a  t_{i}  to every  E_{i}  and  U_{p}  node based on the extracted narrative sequence. This ensures that RPAs can only access memories preceding the current narrative time  t_{i}  during role-playing.



 Refer to caption 
Figure 2. The structure and definition of knowledge graph

 Refer to caption 
Figure 3. The complete pipeline of DREAM. Left: DREAM is sourced from renowned books and processed via an LLM-based pipeline. By classifying the events of the selected character and performing dual-granularity structured extraction, entities are obtained. Middle: Macro-level (yellow) and micro-level (green) nodes are integrated to construct the EMG containing narrative chains. Right: Timestamp filtering is used to dynamically generate character profiles, which are then used in dialogue simulations and evaluated from multiple dimensions by LLMs and humans.




3.2.2. Event Internal Semantics Construction.



Existing extraction approaches, such as dialogue-centric extraction (Li et al., 2023) and chunk-level extraction (Xu et al., 2025b), fail to jointly model global event structure and fine-grained character dynamics over time.
To construct a structured memory framework capable of simultaneously capturing personas and the evolution of  C_{o}  and experiences in literary works, we propose dual-granularity knowledge extraction, as shown in Fig. 2:




Macro-Level Event Context



This level operates at an event-level abstraction, capturing world settings, background information, and character attributes for the  i -th event, denoted as  E_{i} . This structured context enables agents to maintain narrative consistency when reasoning about specific events. We further incorporate a timestamp  t_{i}  into the event sequence to prevent future-event leakage during memory retrieval. For each  E_{i} , we define entities and relations (partially displayed in Fig. 3, details in Table 6) to extract a structured tuple of contextual attributes.






Micro-Level Dynamic Narrative



To capture the causal logic behind character development, we introduce fine-grained  U_{p}  extraction. Specifically, we define  U_{p}  as a fine-grained sub-unit within  E_{i} . Rather than simply recording what happened, we model why it happened through chains of emotion, cognition, and behavior in each associated  U_{p} . The extraction captures character development, emotional and cognitive changes, and behavioral causal relationships within each event. For each event, we define entities and relations to extract a set of structured attributes and define the narrative flow as a directed graph of  U_{p} .




For coreference resolution during graph construction (such as the same Emotion in  E_{i} ), we ensure consistent entity naming via prompt-guided extraction. (Detailed entity and relation definitions, along with extraction prompts, are provided in Appendix A.)




To ensure a coherent narrative structure, we employ an entity resolution strategy that automatically consolidates recurring entities across various event segments. This maintains the continuity of character identities and integrates disparate event nodes into a unified, timeline-based knowledge graph.








3.2.3. Event Causal Structure Construction.



To ensure consistent character memory representation and efficient retrieval, we propose a construction pipeline. Following chronological order with roles and events as core nodes, we combine the extracted nodes into triples through predefined relationships on an event-by-event basis and add them to the graph until the complete EMG is built. We employ a synchronized data ingestion strategy to efficiently fuse structured information from both macro- and micro-levels into the EMG (Fig. 3).




In complex stories, characters do not act randomly; their behaviors are motivated by perceptions and experiences. To integrate this cycle of experience, cognition, and action into the EMG, we design a causal narrative construction mechanism:




Cognitive Chain: This chain models the dynamic evolution of a character’s mental state throughout the narrative. It is achieved by defining entities (e.g., cognition, behavior) and relations (e.g., motivated-by, cognition-update-to) to accurately capture how cognitive states drive behavioral changes. The red lines of the EMG in Fig. 3 show part of the Cognition Chains.




Causal Chain: The causal chain reveals character development. By selecting nodes (e.g., Unit-Plot, Behavior) and relations (e.g., next-plot, motivated-by), we construct a causal chain based on the character’s motivation and experience. This chain explicitly represents the inherent causal dependencies between character behaviors and events, providing a robust structured foundation for scenarios such as plot and behavior generation. The green and blue lines of the EMG in Fig. 3 form a causal narrative chain.








3.3. Memory Retrieval and Dynamic Profile Generation



This section introduces how DREAM utilizes a temporal memory retrieval mechanism to dynamically generate profiles for role-playing. Based on the constructed EMG, we first retrieve the subgraphs corresponding to 8-dimensional (shown in Fig. 3) personas and generate descriptions of personas via the subgraphs.




Through given scenarios or contexts during the role-playing, we retrieve matched event nodes and their corresponding timestamp. Before RPAs generate responses, DREAM rewrites connected causal narrative subgraphs into descriptive paragraphs, so as to realize the dynamic update of profile during the role-playing process.




3.3.1. Hybrid Memory Retrieval Mechanism



To ensure semantic consistency, narrative logical rigor, and retrieval efficiency, while mitigating hallucinations of LLMs during long-range role-playing, we propose a hybrid retrieval a
  - rev_ev_00c0a38bdebd653f27afb9e1 · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [24000, 32000): rchitecture:




Semantic Similarity Retrieval



To retrieve relevant event information, we utilize cosine similarity to perform semantic matching between the descriptions of Event and the current context. This process enables DREAM to efficiently locate top- K  most relevant events. And we obtain the biggest  t_{i}  in these events for temporal retrieval.






Time-Constrained Memory Retrieval



To retrieve Character trait information and uphold strict narrative logic with preventing future leakage, we implement a temporal memory retrieval mechanism. This mechanism restricts the searchable memory space to events occurring before the current timestamp. The mechanism is applied to retrieve events and specific nodes—such as Unit-Plot, and Cognition—ensuring all retrieved details are chronologically valid for the character’s current state.






Structure-based Multi-hop Retrieval



To capture character’s long-range causal dependencies or the abstract evolution of cognition. We leverage the graph structure of the EMG for deep memory retrieval:




Cross-dimensional Retrieval: By traversing relations such as motivated-by and cognition-from, the agent can trace the underlying psychological drivers and cognitive shifts behind a character’s behavior.




Causal Chain Retrieval: When query involves a character’s long developmental history or complex relationships, we implement a multi-hop retrieval strategy, which process initiates from Unit-Plot and propagates along edges to harvest connected Cognition and
Behavior nodes. This allows agents to synthesize details into a coherent causal chain (e.g., linking a past psychological trauma to a current reaction), resulting in dialogue responses with greater personality depth.




Table 1. The performance(%) of DREAM and baselines on the comprehensive role-playing benchmark CoSER. Underlined values indicate best performance across each model, Bold values indicate best performance in all models.


Models	
Methods	
 


Storyline

Consistency
	
Anthropomorphism	
 


Character

Fidelity
	
 


Storyline

Quality
	
Average	


Closed-Source LLMs	


GPT-4o	
RAG	
56.33	
42.96	
42.54	
67.16	
52.50	


GraphRAG	
59.34	
45.62	
43.71	
71.16	
54.96	


GCA	
61.83	
49.66	
47.75	
78.16	
59.35	


DREAM	
67.25	
49.36	
50.45	
84.38	
62.86	


Gemini-2.5-Pro	
RAG	
58.70	
43.79	
45.74	
69.26	
54.37	


GraphRAG	
56.54	
46.22	
46.17	
68.83	
54.44	


GCA	
59.85	
45.83	
46.95	
78.86	
57.87	


DREAM	
63.25	
43.36	
49.75	
81.38	
59.44	


Open-Source LLMs	


LLaMA-3.1-8B	
RAG	
49.77	
40.75	
35.94	
59.76	
46.56	


GraphRAG	
50.34	
41.62	
35.37	
61.29	
47.16	


GCA	
53.63	
45.56	
40.75	
72.86	
53.20	


DREAM	
58.25	
45.85	
45.95	
78.83	
57.22	


Qwen-2.5-72B	
RAG	
53.77	
45.73	
45.54	
68.76	
53.45	


GraphRAG	
55.34	
45.42	
45.12	
70.29	
54.04	


GCA	
58.72	
48.08	
51.49	
74.10	
58.10	


DREAM	
60.36	
49.96	
49.35	
79.38	
59.76	


Role-Playing LLMs	


CharacterGLM-6B	
RAG	
48.36	
41.68	
36.70	
63.86	
47.65	


GraphRAG	
50.74	
43.58	
39.34	
66.21	
49.97	


GCA	
53.33	
45.66	
41.50	
69.14	
52.41	


DREAM	
54.95	
45.46	
42.45	
72.28	
53.79	


CoSER-8B	
RAG	
51.64	
44.68	
39.78	
70.50	
51.65	


GraphRAG	
55.94	
45.96	
42.98	
71.29	
54.04	


GCA	
58.73	
48.56	
46.55	
73.45	
56.82	


DREAM	
60.45	
47.36	
46.15	
78.28	
58.06	








3.3.2. Dynamic Profile Generation



Considering the speed and accuracy of profile generation during dynamic role-playing, we propose the dynamic profile constructed by rewriting the EMG information based on dynamic retrieval.




Event-based Information: We provide an automatic generation method based on incremental updating inspired by Hollmwood (Chen et al., 2024b). We employ LLMs to automatically synthesize multi-dimensional character descriptions derived from the EMG to construct event-based character personalities, including background, appearance, linguistic style, key experience, core motivation, relationship, cognition chains and personality traits.




Dynamic Profile: For the context or a given scenario in the current role-playing, DREAM uses semantic similarity retrieval to obtain the anchor events with  t_{i}  and retrieves the memory subgraph through hybrid retrieval (see 3.3.1), and rewrites the parts of the  \mathcal{R}_{event}  that need to be updated via LLMs. Finally, the profile that is most suitable for the current context is dynamically generated.




Table 2. Results of 3 LLMs with 3 methods on LIFECHOICE. ACC refers to the decision accuracy. +motivation refers to the results with character motivations.


Method	
Model	
ACC	
+motivation	


Profile & Memory	


GraphRAG	
GPT-4o	
68.15	
94.25	


LLaMA-3.1-8B	
61.22	
92.43	


CoSER-8B	
69.94	
95.77	


CHARMAP	
GPT-4o	
69.35	
96.92	


LLaMA-3.1-8B	
65.92	
95.30	


CoSER-8B	
70.14	
95.97	


DREAM	
GPT-4o	
69.97	
97.53	


LLaMA-3.1-8B	
65.29	
95.18	


CoSER-8B	
71.25	
96.03	










4. Experiments



In this section, we comprehensively evaluate DREAM for role-playing ability using the LLM-as-a-judge paradigm (Zheng et al., 2023; Li et al., 2025), human evaluation, and objective multiple-choice tasks.




4.1. Evaluation Metrics



Following CoSER (Wang et al., 2025), we evaluate simulated role-play conversations using GPT-4o as a critic across four key dimensions: (1) Storyline Consistency, (2) Anthropomorphism, (3) Character Fidelity, and (4) Storyline Quality. Assesses the naturalness of simulated conversations, focusing on narrative flow and logical consistency. Detailed rubrics are provided in Appendix C.




For the LIFECHOICE benchmark, we report decision-making accuracy in RPAs on multiple-choice behavioral selections and focus on two key aspects: (1) decision accuracy based on given context and problem (2) decision accuracy with given motivations.




To supplement the indicators lacking in the existing evaluations, we propose TCM benchmark and focus on two key aspects:
(1) coherent temporal memory, and
(2) long-term causal narrative consistency.




We define two metrics to further assess simulated role-playing dialogues:
(1) Future Knowledge Leakage: Assesses whether dialogues avoid future leakage with respect to the current timeline.
(2) Causal Consistency: Assesses whether RPAs behaviors follow causal logic and are grounded in the character’s cognition and experiences.




Table 3. The win rate (%) from the TCM evaluation, Comparing DREAM Based on Memory Retrieval with RAG, GraphRAG and GCA simulation method from CoSER, where DM. refers to DREAM, FKL. refers to Future Knowledge Leakage and CC. refers to Causal Consistency.


Model	
Method	
FKL.	
CC.	


Closed-Source LLMs	


GPT-4o	
DM. vs RAG	
95.37	
79.30	


vs GraphRAG	
91.43	
72.59	


vs GCA	
82.19	
58.12	


Gemini-2.5-Pro	
DM. vs RAG	
93.51	
85.26	


vs GraphRAG	
90.45	
78.91	


vs GCA	
85.19	
63.32	


Open-Source LLMs	


LLaMA-3.1-8B	
DM. vs RAG	
78.45	
78.67	


vs GraphRAG	
80.77	
75.83	


vs GCA	
61.55	
67.35	


Qwen-2.5-72B	
DM. vs RAG	
82.54	
75.85	


vs GraphRAG	
88.32	
69.38	


vs GCA	
78.86	
59.31	


Role-Playing LLMs	


Character-GLM-6B	
DM. vs RAG	
95.67	
82.35	


vs GraphRAG	
93.16	
78.59	


vs GCA	
85.83	
69.95	


CoSER-8B	
DM. vs RAG	
91.45	
72.67	


vs GraphRAG	
88.67	
66.90	


vs GCA	
89.35	
56.33	






4.2. Experimental Settings



Baselines We compare DREAM against four representative baselines: (1) RAG  (Lewis et al., 2020): Retrieves text chunks most semantically similar to the scenario and incorporates them into role-playing prompts for LLM response generation. (2) GraphRAG (Edge et al., 2024): Retrieves nodes and community-level summaries most relevant to the scenario from an indexed entity–relationship knowledge graph, and simulates role-playing by combining task descriptions with retrieved information as prompts. (3) Given-Circumstance Acting (GCA) (Wang et al., 2025): Utilizes LLMs to construct a book-based global static profile containing rich character information, including persona, plots, experiences, and motivations, and simulates conversations based on th
  - rev_ev_c2ae5d3cb2f9e78c5cf6431f · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [32000, 40000): e profile and scenario. (4) CHARMAP (Xu et al., 2025b): Retrieves scenario-specific memories via vector matching and combines them with character profiles for persona-driven decision-making.




Dataset We evaluate DREAM on three datasets:
1) CoSER (Wang et al., 2025): We randomly select 100 books from the test set to evaluate general role-playing ability via dialogue simulation;
2) LIFECHOICE (Xu et al., 2025b): A dataset focusing on RPAs’ decision-making ability in multiple-choice questions, where we randomly select 100 samples for evaluation;
3) TCM: We identify the top 100 books on Goodreads’ Best Books Ever list11
              1
              
              
              
            https://www.goodreads.com/list/show/1.Best_Books_Ever, and select 20 books covering various genres as the evaluation dataset for TCM. By constructing specific scenarios that can detect future knowledge leakage and causal narrative ability, to test the coherent temporal memory and long-term causal narrative consistency of RPAs.




Models Our experiments cover numerous LLMs: 1) Closed-source models, including GPT-4o (Hurst et al., 2024) and Gemini-2.5-Pro (Comanici et al., 2025);
2) Open-source models, including LLaMA-3.1-8B-Instruct (Grattafiori et al., 2024) and Qwen-2.5-72B-Instruct (Yang et al., 2024);
and 3) Role-playing models, including CoSER-8B (Wang et al., 2025) and CharacterGLM-6B (Zhou et al., 2024).




Implementation Details
For each benchmark, following the method outlined in § 3.2.3, we construct EMG with an average of 32 events and 4,087 nodes per graph, and generate 30 challenging evaluation scenarios for each book. We use LLM-as-a-judge to conduct pairwise comparisons of dialogues generated by different methods across TCM metrics (Chen et al., 2024b). We construct an independent EMG for each test role in benchmarks. Implementation Details see Appendix B.




All LLM-based evaluations are conducted using GPT-4o as the judge. We verified the credibility of LLM-as-a-judge through human evaluation by randomly selecting 60 scenarios from the 600 TCM test cases. Results are presented in Appendix D.






4.3. Main Results



Results on CoSER Benchmark



We evaluate DREAM alongside baseline models on the CoSER benchmark to assess general role-playing capabilities. Results, averaged over 10 runs, are presented in Table 1. Benefiting from event-based character profiles and structured knowledge captured in memory, DREAM consistently outperforms baseline models in storyline consistency, achieving a 14.50% improvement and significantly reducing semantic drift in long-term interactions. With the Event Memory Graph (EMG) featuring causal narratives, it not only ensures that each response is consistent with the character in terms of style but also logically based on the causal cognitive chain. Therefore, DREAM excels in storyline quality, achieving a 14.88% improvement and effectively guaranteeing the story generation ability of LLMs in role-playing tasks. In addition, by leveraging dynamic character profiles, DREAM is almost on par with professional role-playing models in terms of anthropomorphism and character fidelity.






Results on LIFECHOICE Benchmark



We evaluate DREAM and other methods on LIFECHOICE for RPAs based on multi-choice questions. As shown in Table 2, on the professional role-playing model CoSER, the accuracy score of DREAM has increased by approximately 1.21 points, and on the general model GPT-4o, DREAM has also achieved an improvement of approximately 1.82 points. Benefiting from the causal chain and ability to prevent future knowledge leakage brought by DREAM, the model can better alleviate the problems of hallucinations and semantic drift in role-playing. It is worth noting that even when adding the motivations provided by the Benchmark, DREAM still maintains a stable performance advantage over closed-source and open-source models, which reflects the robustness and generalization ability of this method in role-playing and memory-related tasks.






Results on TCM Benchmark



Table 3 presents the winning rates of DREAM compared to the baselines in TCM evaluation. Compared with RAG and GraphRAG, DREAM maintains a significant advantage in terms of Future Knowledge Leakage capability because it adds timestamps to character memories, with a win rate of over 90% on Closed-Source and Role-Playing LLMs. Even when limited by the relatively small parameter size of Open-Source LLMs, DREAM still achieves a win rate of over 80%. Moreover, even a relatively comprehensive role-playing method like GCA, in the absence of EMG, performs far worse than DREAM. In terms of Causal Consistency capability, DREAM achieves an overall win rate of approximately 72%. Therefore, it can be seen that incorporating a dynamically retrieved causal cognitive chain into the role-playing process can provide a basis for character behaviors in long-term and evolving role-playing, avoid superficial style imitation, and significantly reduce the problem of model hallucinations.




Table 4. Ablation study results (average scores) on CoSER Test. w/o T.S., w/o M.R. and w/o D.P. refer to removing timestamp, memory retrieval and dynamic profile, respectively.


Model	
Complete	
w/o T.S.	
w/o M.R.	
w/o D.P.	


GPT-4o	
62.86	
58.18	
57.67	
59.37	


Gemini-2.5-Pro	
59.44	
57.03	
57.33	
57.16	


LLaMA-3.1-8B	
57.22	
54.95	
54.16	
55.34	


Qwen-2.5-72B	
59.76	
58.17	
57.45	
58.05	


CharacterGLM-6B	
53.79	
53.15	
53.23	
52.94	


CoSER-8B	
58.06	
56.97	
56.35	
57.17	








4.4. Ablation Study



We conducted ablation studies on the main features of DREAM as shown in Table 4. That is, we design three variants of DREAM by removing timestamp(w/o T.S.), dynamic profile(w/o D.P.) and the memory retrieval capability(w/o M.R.). This comparison was conducted on the CoSER benchmark, aiming to measure the role-playing ability after the lack of key capabilities.




Memory Retrieval (M.R.) has the largest impact. Removing it leads to the most substantial performance drop, approximately 8.9%, highlighting the central role of the constructed EMG in supporting role-playing capabilities. Notably, for high-capacity models like GPT-4o, the score plummets from  62.86  to  57.67 . This underscores that the ability to retrieve causally relevant anchor events is indispensable for maintaining narrative depth in complex role-playing.




Timestamps (T.S.): The integration of timestamps is essential for preventing future knowledge leakage (spoilers). Without T.S., models consistently show a performance decline. This suggests that while LLMs possess strong reasoning capabilities, they require explicit temporal constraints to correctly order retrieved memories.




Dynamic Profile(D.P.) ensures that character cognitions and motivations evolve alongside the narrative. Its removal results in a reduction about 5.4% in character consistency.




In summary, the synergy between the EMG-based retrieval, temporal grounding, and dynamic profiling allows DREAM to achieve superior role-playing fidelity that cannot be matched by any single component in isolation.








5. Conclusions



This paper presents DREAM, a novel framework for role-playing that grounds dynamic character profiles in temporally and causally structured event-centric memory. DREAM transforms static literary texts into Event-Aware Memory Graph (EMG), from which dual-granularity retrievable character profiles are generated and updated via memory retrieval for event-aware role-playing. In addition, we introduce the Temporal Causal Memory (TCM) benchmark to evaluate RPAs’ temporal consistency, memory accuracy, and causal narrative ability, complementing existing role-playing evaluations. Experiments show that DREAM, without task-specific fine-tuning, achieves state-of-the-art results among all evaluated baselines across our proposed TCM benchmark and two existing RPA benchmarks, outperforming existing role-playing models. Our approach demonstrates 
  - rev_ev_2ea4544e8e398eed7fa6f244 · wrk_0d4342e3fe1e3b1ede8f4a58 · parsed_efe81c709f138affa8830e19 [40000, 48000): the effectiveness of structured memory in enhancing the interpretability and fidelity of role-playing agents. Future work will explore memory mechanisms that incrementally integrate interaction-generated dialogues into the EMG, enabling agents to evolve continuously.






Limitations



Despite DREAM’s strong performance on CoSER and TCM benchmarks, it has limitations:
Role-playing fidelity depends on extraction precision—EMG preserves core narrative logic but may abstract fine-grained stylistic details, leaving room for more expressive future modeling.
Though memory construction is a one-time offline process, graph-based multi-hop retrieval and dynamic profile generation incur higher inference latency and token costs than standard vector-based RAG.
Consistent with common benchmarking standards, we use LLM-based judges (Zheng et al., 2023; Li et al., 2025). While aligned with human judgment, these metrics are limited by automated assessment inherent traits, a standard consideration in current narrative evaluation.






Ethics Statement



In this paper, we introduce the DREAM framework. The design and utilization of this framework are strictly guided by ethical principles to ensure its applications yield beneficial outcomes for society. We have curated and extracted sample data from a diverse and representative set of literary novels and plays from both domestic and international sources; these texts are utilized exclusively for the construction and evaluation of natural language processing models, with the objective of advancing scientific research in this field. While our framework is designed to enhance role-playing systems, dialogue generation still retains a degree of unpredictability. Consequently, in high-stakes or sensitive scenarios, it is essential to perform rigorous safety scrutiny on generated responses to ensure their appropriateness. We encourage the responsible use of DREAM for educational, entertainment, and creative purposes, while discouraging any harmful or malicious activities.








References



Ahn et al. (2024)
J. Ahn, T. Lee, J. Lim, J. Kim, S. Yun, H. Lee, and G. Kim

Timechara: evaluating point-in-time character hallucination of role-playing large language models.

arXiv preprint arXiv:2405.18027.

Cited by: §1.


Chen et al. (2024a)
J. Chen, X. Wang, R. Xu, S. Yuan, Y. Zhang, W. Shi, J. Xie, S. Li, R. Yang, T. Zhu, et al.

From persona to personalization: a survey on role-playing language agents.

arXiv preprint arXiv:2404.18231.

Cited by: §1.


Chen et al. (2024b)
J. Chen, X. Zhu, C. Yang, C. Shi, Y. Xi, Y. Zhang, J. Wang, J. Pu, T. Feng, Y. Yang, et al.

Hollmwood: unleashing the creativity of large language models in screenwriting via role playing.

In Findings of the Association for Computational Linguistics: EMNLP 2024,

pp. 8075–8121.

Cited by: §3.3.2,
§4.2.


Chen et al. (2023)
N. Chen, Y. Wang, H. Jiang, D. Cai, Y. Li, Z. Chen, L. Wang, and J. Li

Large language models meet harry potter: a dataset for aligning dialogue agents with characters.

In Findings of the association for computational linguistics: EMNLP 2023,

pp. 8506–8520.

Cited by: §2.2.


Comanici et al. (2025)
G. Comanici, E. Bieber, M. Schaekermann, I. Pasupat, N. Sachdeva, I. Dhillon, M. Blistein, O. Ram, D. Zhang, E. Rosen, et al.

Gemini 2.5: pushing the frontier with advanced reasoning, multimodality, long context, and next generation agentic capabilities.

arXiv preprint arXiv:2507.06261.

Cited by: §4.2.


Dai et al. (2024)
Y. Dai, H. Hu, L. Wang, S. Jin, X. Chen, and Z. Lu

Mmrole: a comprehensive framework for developing and evaluating multimodal role-playing agents.

arXiv preprint arXiv:2408.04203.

Cited by: §2.1.


Edge et al. (2024)
D. Edge, H. Trinh, N. Cheng, J. Bradley, A. Chao, A. Mody, S. Truitt, D. Metropolitansky, R. O. Ness, and J. Larson

From local to global: a graph rag approach to query-focused summarization.

arXiv preprint arXiv:2404.16130.

Cited by: §2.2,
§4.2.


Ellis (1957)
A. Ellis

Rational psychotherapy and individual psychology.

Journal of individual psychology 13 (1), pp. 38.

Cited by: §1.


Fang et al. (2024)
J. Fang, H. Jiang, K. Wang, Y. Ma, S. Jie, X. Wang, X. He, and T. Chua

Alphaedit: null-space constrained knowledge editing for language models.

arXiv preprint arXiv:2410.02355.

Cited by: §2.2.


Grattafiori et al. (2024)
A. Grattafiori, A. Dubey, A. Jauhri, A. Pandey, A. Kadian, A. Al-Dahle, A. Letman, A. Mathur, A. Schelten, A. Vaughan, et al.

The llama 3 herd of models.

arXiv preprint arXiv:2407.21783.

Cited by: §4.2.


He et al. (2025)
K. He, Y. Huang, W. Wang, D. Ran, D. Sheng, J. Huang, Q. Lin, J. Xu, W. Liu, and M. Feng

Crab: a novel configurable role-playing llm with assessing benchmark.

In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 15030–15052.

Cited by: §1,
§2.1.


Hu et al. (2025)
Y. Hu, S. Liu, Y. Yue, G. Zhang, B. Liu, F. Zhu, J. Lin, H. Guo, S. Dou, Z. Xi, et al.

Memory in the age of ai agents.

arXiv preprint arXiv:2512.13564.

Cited by: §2.2.


Hurst et al. (2024)
A. Hurst, A. Lerer, A. P. Goucher, A. Perelman, A. Ramesh, A. Clark, A. Ostrow, A. Welihinda, A. Hayes, A. Radford, et al.

Gpt-4o system card.

arXiv preprint arXiv:2410.21276.

Cited by: §4.2.


Lewis et al. (2020)
P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, et al.

Retrieval-augmented generation for knowledge-intensive nlp tasks.

Advances in neural information processing systems 33, pp. 9459–9474.

Cited by: §4.2.


Li et al. (2023)
C. Li, Z. Leng, C. Yan, J. Shen, H. Wang, W. Mi, Y. Fei, X. Feng, S. Yan, H. Wang, et al.

Chatharuhi: reviving anime character in reality via large language model.

arXiv preprint arXiv:2308.09597.

Cited by: §1,
§2.2,
§3.2.2.


Li et al. (2025)
D. Li, B. Jiang, L. Huang, A. Beigi, C. Zhao, Z. Tan, A. Bhattacharjee, Y. Jiang, C. Chen, T. Wu, et al.

From generation to judgment: opportunities and challenges of llm-as-a-judge.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 2757–2791.

Cited by: §4,
Limitations.


Liao et al. (2025)
C. Liao, K. Wang, Y. Wu, F. Huang, and Y. Li

MOA: multi-objective alignment for role-playing agents.

arXiv preprint arXiv:2512.09756.

Cited by: §2.1.


Liu et al. (2025)
C. Liu, Y. Lu, F. Ye, J. Li, X. Chen, F. Ren, Z. Tu, and X. Li

CogDual: enhancing dual cognition of llms via reinforcement learning with implicit rule-based rewards.

In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing,

pp. 27295–27324.

Cited by: §2.1.


Lu et al. (2024)
K. Lu, B. Yu, C. Zhou, and J. Zhou

Large language models are superpositions of all characters: attaining arbitrary role-play via self-alignment.

In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),

pp. 7828–7840.

Cited by: §1,
§2.1.


Occhipinti et al. (2024)
D. Occhipinti, S. S. Tekiroğlu, and M. Guerini

Prodigy: a profile-based dialogue generation dataset.

In Findings of the Association for Computational Linguistics: NAACL 2024,

pp. 3500–3514.

Cited by: §2.1.


Park et al. (2023)
J. S. Park, J. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein

Generative agents: interactive simulacra of human behavior.

In Proceedings of the 36th annual acm symposium on user interface software and technology,

pp. 1–22.

Cited by: §1.


Tang et al. (2025)
Y. Tang, K. Chen, M. Yang, Z. Niu, J. Li, T. Zhao, and M. Zhang

Thinking in character: advancing role-playing agents with role-aware reasoning.

arXiv preprint arXiv:2506.01748.

Cited by: §2.1.


Tseng et al. (2024)
Y. Tseng, Y. Huang, T. Hsiao, W. Chen, C. Huang, Y. Meng, and Y. Chen

Two tales of persona in llms: a survey of role-playing and personalization.

arXiv preprint arXiv:2406.01171.

Cited by: §1.


Wang et al. (2024)
N. Wang, Z. Peng, H. Que, J. Liu, W. Z

### NP-3 · 比较证据不足，尚不能作出新颖性判断

提出角色动机识别下游评测任务：给定角色名、四维角色画像、角色决策及动机问题和候选答案，要求模型选择反映该角色动机的答案；其题目围绕具体情境中的角色决策构造，并以人工筛选保障题目质量。

**Reviewer 裁定：** 比较证据不足，尚不能作出新颖性判断  
**裁定理由：** 现有唯一保留的参考文献卡片仅能确认其涉及漫画叙事理解、角色归属及人工标注等相关背景；对角色动机选择任务的完整输入与作答方式、以具体决策构造题目并设置干扰动机选项、以及由两名标注者筛选题目均为未知。局部材料未提及这些机制不能证明其不存在，因此目前既不能确认单篇文献披露了目标特征组合，也不能据此判定该组合具有新颖性。  
**置信度：** 0.98  
**报告摘要：** 已有研究Re:Verse评测长篇漫画叙事理解，涵盖对话与内心想法的角色归属、跨页时间推理及视觉问答，并使用人工标注和文本对齐。与本查新点围绕角色具体决策设置动机问题、候选答案及干扰动机选项的任务相比，现有材料未能确认其采用相同的输入与作答形式，也未确认由两名标注者筛选动机题目。由于这些具体机制在已读材料中尚未得到核实，且未提及不等于不存在，目前不足以判断该查新点的新颖性。  
**未完成原因：** 比较证据不足，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_f02794d52796bc33766fac5b：已读材料可用于有限比较：Re:Verse 明确评测长篇漫画叙事理解，并包含对话提取与角色归属、跨页时间推理及视觉问答等任务；其数据由漫画页面、文本标注和轻小说文本对齐构成。已读部分没有说明角色动机候选答案任务的输入机制、以决策为核心并设置干扰动机选项的题目构造，也没有说明由两名标注者筛选生成题目。故可确认其叙事理解评测背景及角色相关任务类型，但这些具体机制仍未知；局部未提及不代表整篇文献没有。
F1：已读材料说明角色相关任务是定位文本元素、区分对话与内心想法并依据视觉线索归属角色；这确认了角色归属评测，但未说明角色名、四维画像、决策动机问题及候选答案选择机制，故不足以判断该输入与作答特征。
F2：已读材料描述对话定位与角色归属，以及跨页预测和视觉问答，但没有确认题目是否围绕具体情境中的角色决策构造，也未说明正确答案与干扰动机选项；因此该题目机制无法判断。
F3：已读材料提到人工标注漫画页面、文本类别和语义对齐，并称数据集包含人工标注页面及专家手工调整的文本对齐；这些是数据标注与对齐流程，不足以确认生成题目由两名标注者筛选，也未确认该筛选机制。 (cards: card_264c19d0260c1f452e43d65d)

**原文核验证据：**
  - rev_ev_9a740df50fcd8ebd4419f421 · wrk_f02794d52796bc33766fac5b · parsed_4047656dd2af3b22119ef303 [0, 8000): 





 [Uncaptioned image] 

 Re:Verse - Can Your VLM Read a Manga?




Aaditya BaranwalUniversity of Central FloridaOrlando, FL, USA

Email: aaditya.baranwal@ucf.edu

  
Madhav KatariaIndian Institute of Technology, JodhpurKarwar, RJ, IN

Email: b23ch1025@iitj.ac.in

  
Naitik AgarwalIndian Institute of Technology, VaranasiVaranasi, UP, IN

Email: naitikagrawal838@gmail.com

  
Yogesh Singh RawatUniversity of Central FloridaOrlando, FL, USA

Email: yogesh@crcv.ucf.edu

  
Shruti VyasUniversity of Central FloridaOrlando, FL, USA

Email: shruti@ucf.edu



Abstract

    
Current Vision Language Models (VLMs) demonstrate a critical gap between surface-level recognition and deep narrative reasoning when processing sequential visual storytelling. Through a comprehensive investigation of manga narrative understanding, we reveal that while recent large multimodal models excel at individual panel interpretation, they systematically fail at temporal causality and cross-panel cohesion, core requirements for coherent story comprehension. We introduce a novel evaluation framework that combines fine-grained multimodal annotation, cross-modal embedding analysis, and retrieval-augmented assessment to systematically characterize these limitations.

    
Our methodology includes (i) a rigorous annotation protocol linking visual elements to narrative structure through aligned light novel text, (ii) comprehensive evaluation across multiple reasoning paradigms, including direct inference and retrieval-augmented generation, and (iii) cross-modal similarity analysis revealing fundamental misalignments in current VLMs’ joint representations. Applying this framework to Re:Zero manga across 11 chapters with 308 annotated panels, we conduct the first systematic study of long-form narrative understanding in VLMs through three core evaluation axes: generative storytelling, contextual dialogue grounding, and temporal reasoning. Our findings demonstrate that current models lack genuine story-level intelligence, struggling particularly with non-linear narratives, character consistency, and causal inference across extended sequences. This work establishes both the foundation and practical methodology for evaluating narrative intelligence, while providing actionable insights into the capability of deep sequential understanding of Discrete Visual Narratives beyond basic recognition in Multimodal Models.

    
Project Page: https://re-verse.vercel.app

    
Github: https://github.com/eternal-f1ame/Re-Verse

  










    
 [Uncaptioned image] 


    

Figure 1: Re:Verse Multimodal Annotation Examples.
Two representative examples from our dataset demonstrate the fine-grained alignment between visual manga content and narrative text. Each example shows the original manga page (left) paired with its corresponding aligned narrative text (right), where <D></D> tags indicate spoken dialogue (displayed in cyan) and <T></T> tags indicate internal thoughts (displayed in red). This precise cross-modal correspondence enables systematic evaluation of vision-language models’ ability to understand sequential narrative structure, character consistency, and temporal progression. The semantic markup facilitates a comprehensive assessment of both surface-level text recognition and deep narrative comprehension capabilities across extended manga sequences.


  



1 Introduction



Manga represents a rich and distinctive form of multimodal storytelling that blends expressive artwork, diverse panel layouts, and text embedded directly within images. Unlike standard natural images, understanding manga requires following visual and textual cues across multiple panels, interpreting characters’ emotions, and tracking complex storylines [8]. These narratives often include non-linear timelines, inner thoughts, and symbolic visuals, making them uniquely challenging for computational models [36].




As vision-language models (VLMs) continue to advance multimodal understanding [23, 16, 19], applying them to manga opens exciting possibilities for supporting human creativity. Models that can understand manga could help creators edit, summarize, or expand their stories, acting as intelligent assistants that comprehend narrative flow [26]. To be truly useful, such models must follow context over many panels, recognize characters consistently, and reason about subtle visual and textual elements in a human-like manner. However, most existing benchmarks for manga understanding are limited in scope, focusing primarily on multiple-choice or classification-based tasks that operate at individual panel levels [1, 12, 3], without capturing broader narrative understanding or the full complexity of manga storytelling. This complexity often relies on events spread across multiple pages, emotional shifts, and implied information that requires sophisticated reasoning across extended sequences [13, 9]. To support the next generation of intelligent systems for manga, there is a critical need for benchmarks that evaluate models on their ability to follow long-range context, generate coherent summaries, and make narrative predictions for this intermediate modality of discrete visual narratives, sequences or exerpts. [31].




To address this fundamental gap, we introduce Re:Verse, a comprehensive benchmark for sequential narrative understanding in manga, designed to evaluate whether models can track and interpret story progression across entire chapters. Re:Verse is constructed from Arc 1 of Re:Zero [21, 20], a popular manga known for its intricate storytelling involving reincarnation loops and temporal resets. These narrative elements make Re:Zero an ideal testbed for evaluating long-range reasoning and panel-to-panel coherence in non-linear narratives [25]. Our benchmark contains 308 manually annotated panels from 11 chapters, with each panel including: (i) fine-grained bounding boxes and semantic tags for dialogue, thoughts, and key scene elements, and (ii) manually curated alignment with corresponding Re:Zero light novel passages, providing precise grounding (for detailed schematic procedure refer Figure 2).




We evaluate both open-source and proprietary models (with major focus on opensourced VLMs) [39, 4, 29, 22] across a comprehensive set of narrative tasks. Our findings reveal that while current models can extract surface-level semantics, they systematically struggle with maintaining narrative coherence, understanding character motivations, and handling temporal dependencies—particularly in stories with non-linear structures like Re:Zero [5, 33].




The contributions of this paper are:


• 

We introduce Re:Verse, a novel benchmark for manga narrative understanding, featuring 308 annotated panels with aligned visual and textual data that enables systematic evaluation of long-form narrative comprehension.




• 

We conduct comprehensive evaluation of state-of-the-art vision-language models across three challenging tasks: story generation, dialogue grounding, and temporal reasoning, revealing current fundamental limitations.




• 

We provide detailed analysis of model performance that characterizes key gaps in long-range coherence and multimodal narrative comprehension, establishing a foundation for future research in sequential visual storytelling.







 Refer to caption 
Figure 2: 
Re:Verse curation and annotation pipeline. Raw manga panels and light novel text are aligned via manual bounding box annotation, text classification (<D>, <T>), and semantic grounding, yielding synchronized visual, spatial, and narrative structure.





2 Related Work



Table 1: 
Comparison of Re:Verse with existing benchmarks. Re:Verse provides chapter-length narrative evaluation with aligned textual grounding, enabling systematic assessment of story comprehension.
Task abbreviations: NG = Narrative Grounding, DA = Dialogue Attribution, TR = Temporal Reasoning.
Evaluation types: HE = Human Evaluation, AE = Automatic Evaluation, LLM-Bas
  - rev_ev_1c25825b204055d76626e996 · wrk_f02794d52796bc33766fac5b · parsed_4047656dd2af3b22119ef303 [8000, 16000): ed Evaluation.





Benchmark	
Temporal Span	
Tasks	
Evaluation Focus	
Aligned Text	
Evaluation Methods	




Manga109 [1]	
Single	
SP, OCR	
Structural Analysis	
–	
AE	


MangaUB [12]	
Short-seq	
VQA, PC	
Panel Relations	
–	
AE (CircularEval)	


MangaVQA [3]	
2-Page	
VQA	
Spread Understanding	
–	
AE	


CoMix [31]	
Single	
Multi-task	
Integrated Reasoning	
–	
AE	


Re:Verse (Ours)	
Chapter-length	
NG, DA, TR	
Narrative Intelligence	
✓	
HE, AE, LE	







Computational analysis of comics and manga has evolved from structural detection to narrative comprehension, progressing through three stages: foundational datasets, task-specific benchmarks, and modern narrative understanding with Large Multimodal Models (LMMs).




Foundational Datasets for Structural Analysis




Early research established large-scale datasets for fundamental tasks. Manga109 remains influential, providing 109 volumes with detailed annotations for panels, text, characters, and faces [1], driving manga-specific structural analysis and computational comic understanding [8]. To diversify artistic styles, datasets like COMICS, eBDtheque [10], and DCM772 [32] introduced American and European comics, though often with automated text extraction quality issues. COMICS Text+ addressed this with high-quality OCR benchmarks for Western comics [28]. These efforts established foundations for parsing visual grammar and understanding multimodal sequential storytelling [36].




Task-Specific Benchmarks and Integrated Reasoning




Subsequent work developed specialized benchmarks for integrated tasks. The Comic Onomatopoeia (COO) dataset extended Manga109 for recognizing stylized sound effects [2], while foundational work on "closure" between panels [13] established theoretical frameworks for sequential image comprehension. CoMix introduced comprehensive multi-task evaluation including speaker identification and dialogue generation [31], notably incorporating American comics to reduce manga over-representation and shifting focus from single-task to multi-task reasoning. Complementary efforts include M2C for manga complement generation [11] and MaRU for manga understanding [27].






 Refer to caption 
(a) Generative Setup: Story and Summary Generation.


 Refer to caption 
(b) Temporal Reasoning: Page-Predictions and Visual Question-Answering.



Figure 3: 
Overview of experimental setups used to evaluate narrative understanding.
3(a) depicts the Generative Tasks, where a Vision-Language Model (VLM) is prompted to either (i) synthesize detailed narratives (Story Generation) or (ii) produce concise plot summaries (Summary Generation)
3(b) shows the Temporal Reasoning Tasks, (i) Next Page Prediction, where VLM selects the correct continuation of a story, (ii) Intermediate Page Prediction tests inference over missing narrative, and (iii) VQA for overall narrative understanding.


 Refer to caption 
Figure 4: Grounding Setup: Text Detection, Classification, and Association with characters to evaluate in-page understanding.


Towards Narrative Comprehension with LMMs




The advent of LMMs [23, 16, 19, 39, 4] catalyzed deeper narrative understanding evaluation. MangaUB performed fine-grained LMM analysis on single-panel recognition and multi-panel comprehension, identifying panel connections as key challenges [12]. MangaVQA advanced this with VQA tasks on two-page spreads, better emulating human reading and requiring cross-context synthesis [3]. Recent work explored sequential image-to-text reasoning [30] and cross-modal alignment [14, 17].




"From Panels to Prose" represents the most ambitious goal, generating full literary prose from manga pages including dialogue, descriptions, and actions [24]. Parallel developments in story evaluation [5, 33, 37] and narrative coherence assessment [7, 34, 35, 6] provided theoretical frameworks, while temporal reasoning benchmarks like TOMATO [25] addressed temporal causality challenges. The field benefits from cognitive science research on visual narrative structure [9] and comprehensive surveys of multimodal capabilities [18, 38, 15].




While these benchmarks have pushed the field from structural detection towards contextual reasoning, they predominantly operate on short sequences or isolated tasks (Table 1). A significant gap remains in evaluating the ability of LMMs to maintain **long-form narrative coherence** across entire chapters or story arcs. Our work, Re:Verse, is designed to fill this specific void. By providing a continuous, chapter-length dataset with aligned narrative text, it introduces the first benchmark focused on assessing temporal causality, character consistency, and story-level cohesion—aspects not systematically measured by prior work.






3 Re:Verse Benchmark



To address the fundamental limitations in existing benchmarks for sequential visual narratives, we introduce Re:Verse, a comprehensive benchmark designed to evaluate VLMs’ ability to understand long-form manga narratives. Unlike existing benchmarks that focus on isolated panels or short sequences, Re:Verse systematically evaluates three critical aspects of narrative intelligence: story synthesis, character grounding, and temporal reasoning.




3.1 Dataset Construction



We construct our benchmark from Volume 1 of Re:Zero - Starting Life in Another World, chosen for its complex narrative structure featuring time-loop mechanics, diverse character interactions, and sophisticated visual storytelling. The dataset comprises 308 meticulously annotated manga pages spanning 11 chapters, with each page containing:




Spatial Annotations. Every text bubble, thought bubble, and scene element is precisely localized with bounding boxes and semantic tags. This fine-grained spatial grounding enables evaluation of visual-textual integration.




Narrative Alignment. An expert annotator with comprehensive series knowledge manually adapted corresponding light novel passages to achieve one-to-one narrative correspondence with manga content. This alignment provides ground truth for story-level evaluation tasks.




Sequential Structure. Pages are organized to preserve narrative flow and temporal dependencies, enabling systematic evaluation of long-range coherence and causal reasoning across extended sequences as in the original work.






3.2 Analysis Framework



Our analysis framework systematically probes narrative understanding through three task categories (Figure 3):




Story Synthesis Tasks. We evaluate models’ holistic narrative understanding through two generative tasks. Story Generation requires models to transform entire manga chapters into coherent prose narratives. Cross-modal Summarization evaluates models on summarizing both manga pages and their corresponding light novel text independently, quantifying comprehension and inference gaps and misses introduced in the visual storytelling modality.




Character Grounding Tasks. Dialogue Extraction and Attribution task requires models to spatially locate text elements, classify their semantic types (dialogue vs. thoughts), and correctly attribute them to characters using visual cues.




Temporal Reasoning Tasks. We frame temporal understanding through objective measures. Next Page Prediction  (NPP)  and Intermediate Page Prediction  (IPP)  evaluates models’ ability to infer missing narrative events by predicting pages that bridge non-consecutive sequences. We predict the 6th and 11th page given the 5 and 10 consecutive prior pages, respectively, for  NPP , and predict the missing page in a 2-missing-2 page and 3-missing-3 page setup for  IPP . Visual Question Answering employs 55 complex questions requiring information across multiple pages.






3.3 Evaluation Methodology



Our evaluation protocol builds upon and extends prior frameworks such as SCORE [37] and AIStorySimilarity [7]. Unlike binary or pass/fail approaches, our methodology introduces proportional penalty systems, minimum score thresholds, and state-based increment
  - rev_ev_aedfc7ddd0bc2dfbbab46409 · wrk_f02794d52796bc33766fac5b · parsed_4047656dd2af3b22119ef303 [16000, 24000): al evaluation, enabling fine-grained differentiation of narrative quality. We employ both an LLM (GPT-4o [22]) and automated metrics (BERTScore, ROUGE, STTR, lexical density, NER density), with statistical significance testing and embedding-based cross-modal alignment (details in supplementary). Temporal reasoning tasks use accuracy measures within VQA frameworks. Cross-modal alignment is assessed through correlation analysis and embedding quality metrics using four vision encoders (BLIP, CLIP, SIGLIP, ALIGN).




Data Processing Pipeline. All manga pages undergo standardized preprocessing: resized to  224\times width  pixels while maintaining aspect ratio. Text annotations preserve dialogue tags  (\textlangle D\textrangle\textlangle/D\textrangle)  and thought tags  (\textlangle T\textrangle\textlangle/T\textrangle)  to maintain narrative structure distinctions crucial for evaluation. Character and entity names undergo manual validation using spaCy’s named entity recognition enhanced with Re:Zero story-specific terminology (pronouns, salutations, honorifics, etc.).




Metric Standardization. NER density calculation uses character mention ratios to total word count. STTR employs sliding window approach (window size 50, step size 10) following standard text quality assessment. BERTScore utilizes bert-base-uncased with default settings for robust semantic similarity assessment. All results include confidence intervals ensuring statistical reliability.




This comprehensive evaluation framework enables systematic characterization of current VLM limitations in sequential visual narrative understanding, providing actionable insights for developing models with genuine narrative intelligence (understanding and generation) capabilities.








4 Analysis



We analyze VLM performance across story synthesis, visual-textual integration, and temporal reasoning. Our findings reveal systematic challenges in processing manga’s discrete temporal structure, where narrative meaning emerges from discontinuous visual sequences. This analysis identifies the inferent gap—narrative discontinuity between pages requiring inference of missing story elements—as a fundamental bottleneck for current VLMs.




Model Selection Rationale. We focus on open-source VLMs rather than proprietary models for several critical reasons: (1) Data contamination prevention—Re:Zero’s popularity likely exposes proprietary models to extensive training data contamination, making unbiased evaluation impossible; (2) Reproducibility requirements—academic benchmarks require stable, accessible models that enable reproducible research; (3) Evaluation scale and cost—comprehensive assessment across 308 pages with multiple tasks would be prohibitively expensive with proprietary APIs; and (4) Democratization of comics understanding—as open-source VLMs excel in video understanding, it is essential to democratize sequential visual narrative capabilities. This focus enables actionable insights for the broader research community while ensuring evaluation integrity.




4.1 Story Synthesis: Consistency Failures



Our story generation evaluation reveals systematic narrative coherence limitations across all models. Table 2 summarizes performance across six metrics, showing consistent gaps compared to human-authored narratives.




Table 2: Story generation performance across VLMs showing systematic character consistency failures and quality degradation compared to human narratives. NER density measures character mention frequency; STTR measures narrative tone and style.




Model	
NER Density	
STTR	
Length	
F1	
ROUGE-1	
Lexical Density	




InternVL3-2B	
0.023	
0.71	
89.4	
0.803	
0.143	
0.54	


Ovis2-2B	
0.012	
0.72	
102.7	
0.765	
0.135	
0.55	


Qwen2.5-VL-3B	
0.027	
0.78	
96.8	
0.814	
0.152	
0.55	


InternVL3-8B	
0.012	
0.81	
95.1	
0.817	
0.151	
0.56	


Ovis2-8B	
0.010	
0.78	
98.3	
0.805	
0.149	
0.56	


Qwen2.5-VL-7B	
0.015	
0.80	
101.2	
0.823	
0.156	
0.55	


InternVL3-14B	
0.009	
0.81	
97.6	
0.819	
0.165	
0.57	


Ovis2-16B	
0.019	
0.79	
93.4	
0.831	
0.173	
0.56	


Gold Standard	
0.087	
0.82	
156.2	
1.000	
1.000	
0.61	







The most critical finding is systematic character consistency failure. Named Entity Recognition (NER) density ranges from 0.009 to 0.027 across VLMs, representing a 3-10x gap compared to the gold standard of 0.087. Even the best performing model (Qwen2.5-VL-3B) falls 69% short of human performance, indicating models cannot maintain character references across extended sequences. Quality metrics reveal additional degradation: Surface-form Type-Token Ratio (STTR) values range from 0.71 to 0.81 compared to 0.82 for human narratives, while generated content is systematically shorter (89-102 vs. 156 words) with lower lexical density. These patterns indicate models generate repetitive, formulaic content rather than nuanced narratives capturing rich character interactions.




Cross-modal Processing. Our cross-modal analysis (Table. 4 Summarization) compares corresponding content processing through text versus manga pages, revealing consistently close scores for automated metrics with gaps of just ranging from 1.1-3.2% BERTScore F1 points. Evidently, the close vicinity of the two scores establishes that automated metrics alone are nonsensical in the evaluation of narrative summarisation from visual content.






4.2 Character Grounding: Attribution Failures



We conducted a two-stage evaluation of dialogue extraction and character affiliation, revealing a critical breakdown in character-dialogue relationships. Table 3 shows volume-wide performance across all models, aggregated from chapter-level evaluations.




Table 3: Character dialogue extraction and attribution performance demonstrating the critical disconnect between spatial text detection and character-dialogue grounding across VLMs.




Model	
Recall	
Precision	
F1-Score	
Character Accuracy	




Qwen2.5-VL-3B	
23.75%	
21.84%	
22.25%	
1.11%	


Ovis-8B	
17.47%	
9.89%	
9.84%	
0.85%	


InternVL-14B	
29.17%	
20.65%	
23.08%	
0.00%	







The results reveal a catastrophic disconnect between dialogue extraction and character understanding. While models achieve modest F1-scores for dialogue extraction (9.84%-23.08%), character attribution accuracy is near-zero (0.00%-1.11%). Most strikingly, InternVL-14B completely fails to correctly attribute any dialogue to characters despite achieving the highest extraction F1-score of 23.08%, while Qwen2.5-VL-3B manages only 1.11% character accuracy.




These character attribution failures provide direct mechanistic evidence for the systematic character consistency gaps observed in our story generation experiments. The near-zero character accuracy scores demonstrate that current VLMs cannot establish the integrated visual-textual understanding necessary to ground dialogue in character identities—a fundamental requirement.






4.3 Visual-Textual Integration



We evaluate VLM performance on visual-textual integration and temporal reasoning tasks. Manga represents a unique middle modality where visual and textual information are spatially integrated, requiring simultaneous processing across multiple cognitive dimensions (Table 4).




Table 4: Comprehensive Performance across Visual-Textual Integration and Temporal Reasoning tasks. Cross-modal penalties reveal processing degradation (TI = Text Input, VI = Visual Input), spatial localization succeeds but text extraction fails, while InternVL3-8B uniquely benefits from longer context and larger context gaps improve intermediate prediction.



	
Summarization	
Bubble Detection	
Next-Page Pred.	
Inter-Page Pred.	


Model	
TI	
VI	
IoU \uparrow 	
Prec \uparrow 	
Rec \uparrow 	
F1 \uparrow 	
5p@1 \uparrow 	
10p@1 \uparrow 	
5pMRR \uparrow 	
10pMRR \uparrow 	
2p@1 \uparrow 	
3p@1 \uparrow 	
2pMRR \uparrow 	
3pMRR \uparrow 	


InternVL3-2B	
 0.834 	
 0.802 	
 0.610 	
0.394	
 0.218 	
 0.281 	
 4.0 %	
 8.9 %	
 0.350 	
 0.378 	
 13.6 %	
 18.2 %	
 0.285 	
 0.332 	


  - rev_ev_764ca1ee8a7c52d8da027b88 · wrk_f02794d52796bc33766fac5b · parsed_4047656dd2af3b22119ef303 [24000, 32000): 
Ovis2-2B	
 0.833 	
 0.811 	
 0.580 	
 0.065 	
 0.054 	
 0.059 	
 40.9 %	
 27.3 %	
 0.581 	
 0.477 	
 22.7 %	
 31.8 %	
 0.398 	
 0.477 	


Qwen2.5-VL-3B	
 0.837 	
 0.810 	
0.630	
 0.088 	
 0.051 	
 0.064 	
 20.0 %	
 15.6 %	
 0.479 	
 0.411 	
 15.9 %	
 20.5 %	
 0.318 	
 0.367 	


InternVL3-8B	
 0.835 	
 0.808 	
 0.609 	
0.472	
0.255	
0.331	
43.2%	
50.0%	
0.716	
0.750	
36.4%	
43.2%	
0.523	
0.614	


Ovis2-8B	
 0.844 	
0.820	
 0.608 	
 0.057 	
 0.049 	
 0.053 	
 35.5 %	
 31.8 %	
 0.531 	
 0.477 	
 25.0 %	
 34.1 %	
 0.432 	
 0.523 	


Qwen2.5-VL-7B	
0.845	
 0.817 	
0.611	
 0.221 	
 0.263 	
 0.240 	
 25.0 %	
 22.7 %	
0.544	
0.511	
 18.2 %	
 25.0 %	
 0.356 	
 0.432 	


InternVL3-14B	
 0.842 	
0.823	
 0.607 	
 0.335 	
0.352	
0.343	
 4.7 %	
 13.6 %	
 0.423 	
 0.439 	
 20.5 %	
 27.3 %	
 0.367 	
 0.455 	


Ovis2-16B	
0.844	
0.833	
 0.609 	
 0.234 	
 0.231 	
 0.233 	
35.0%	
29.5%	
 0.567 	
 0.523 	
29.5%	
36.4%	
0.477	
0.550	





Table 4 reveals critical patterns across all evaluation dimensions. For visual-textual integration, all models achieve reasonable spatial localization (IoU 0.580-0.630) but suffer severe text extraction failures with F1 scores below 0.25. This visual-textual integration bottleneck explains the visual processing penalties observed in summarization experiments. For temporal reasoning, InternVL3-8B shows remarkable improvement with longer context (43.2%→50.0% top-1 accuracy) while most models degrade, and the intuitive narrative constraint emerges where models consistently perform better on 3-missing-3 page scenarios than 2-missing-2 page ones.






4.4 Temporal Reasoning: The Inferent Gap



Our temporal reasoning experiments directly probe the inferent gap through next-page and intermediate-page prediction tasks. The results reveal architecture-dependent processing differences and counterintuitive patterns that illuminate fundamental challenges in narrative understanding.







(a) In-Chapter Analysis




(b) Over-Chapter Analysis



Figure 5: 
5(a): Mean Reciprocal Rank (MRR) across all chapters (x-asis: chapter number; y-axis: average MMR Scores), highlighting the cosistent overall poor scores on retrieving the visual counterpart provided the text.
5(b): Mean Reciprocal Rank (MRR) across pages of Chapter 7 (x-asis: page index; y-axis: MMR Score), highlighting the poor scores on retrieving the visual counterpart provided the text within the confines of a specific chapter.



Architecture-Dependent Processing Differences. Our analysis reveals that architecture design impacts comics understanding more significantly than parameter count. The InternVL3-8B model’s superior performance over larger models from other architectures suggests specialized temporal processing mechanisms are crucial. Notably, the Ovis2 series demonstrates dramatic scale-dependent improvement (16B model shows only 1.1 point cross-modal penalty vs. 2.2 points for 2B model), while Qwen2.5-VL maintains consistent 2.7-2.8 point penalties across scales, indicating architecture-specific scaling behaviors for visual narrative processing, even in non-performant scores.






4.5 Semantic Discontinuity in Narratives



Our retrieval experiments using four vision encoders (BLIP, CLIP, SIGLIP, ALIGN) provide quantitative evidence for semantic discontinuity in comics. Chapter-wise similarity analysis reveals highly variable semantic patterns demonstrating the inferent gap within and over the chapters.



 Refer to caption 
Figure 6: Chapter 7 similarity heatmap demonstrating semantic discontinuity patterns between manga pages and corresponding text using SIGLIP encoder. Irregular patterns reveal the inferent gap challenge in sequential narrative understanding.


Figure 6 shows that vision encoders struggle to maintain semantic continuity between consecutive pages. SIGLIP similarity scores range from -0.088 to 0.230, with negative scores indicating semantically orthogonal sequential pages. Volume-wide retrieval performance is consistently poor across all embedding methods (0.047-0.076 normalized similarity). CLIP achieves the highest performance at 0.076, representing less than 8% of theoretical maximum.




Chapter-Specific Embedding Patterns. Our analysis reveals systematic patterns in semantic discontinuity: early chapters (1-3) show highest semantic discontinuity with similarity ranges of 0.1-0.3 across all encoders, particularly challenging during character introduction sequences; mid-chapters (4-7) demonstrate moderate discontinuity (0.2-0.4 ranges) during plot development; while late chapters (8-11) achieve best coherence (0.3-0.5 ranges) in action-oriented sequences, suggesting current vision encoders are more amenable to visual action than narrative dialogue.






4.6 VQA: Temporal Reasoning Degradation



Our comprehensive Visual Question Answering evaluation across all 11 chapters provides direct evidence of systematic temporal reasoning failures (Table 5). The results demonstrate severe temporal reasoning limitations, with overall performance averaging only 1.43/5.0 (28.5% accuracy).




Table 5: VQA performance across narrative progression stages (0–5 scale). Later chapters reveal consistent degradation in reasoning ability. Bold-underline marks top 2 models overall.




Model	
Ch 1-2 \uparrow 	
Ch 3-4 \uparrow 	
Ch 5-6 \uparrow 	
Ch 7-8 \uparrow 	
Ch 9-10 \uparrow 	
Ch 11 \uparrow 	
Overall \uparrow 	




InternVL3-2B	
1.50	
1.50	
1.30	
1.10	
1.20	
1.00	
1.29	


Ovis2-2B	
2.00	
1.50	
1.30	
1.40	
1.00	
1.20	
1.42	


Qwen2.5-VL-3B	
1.80	
1.30	
1.60	
1.00	
1.20	
1.20	
1.36	


InternVL3-8B	
1.20	
1.30	
1.70	
1.50	
1.40	
0.80	
1.36	


Ovis2-8B	
1.80	
1.60	
1.40	
1.40	
1.50	
0.80	
1.47	


Qwen2.5-VL-7B	
2.10	
1.20	
1.30	
1.80	
2.50	
1.00	
1.71	


InternVL3-14B	
1.90	
1.40	
1.50	
1.60	
1.45	
0.80	
1.50	


Ovis2-16B	
1.80	
1.50	
1.50	
1.50	
1.20	
0.80	
1.44	







The results demonstrate severe temporal reasoning limitations, with overall performance averaging only 1.43/5.0 (28.5% accuracy). Critically, 7/9 models show performance degradation from early to late chapters (0.20-0.65 point drops). Chapter 11’s narrative climax proves most challenging, with 8/9 models achieving lowest performance (0.80-1.20/5.0). This systematic temporal degradation provides direct evidence that VLMs struggle as narrative complexity accumulates across discrete visual sequences. High chapter-wise variance (standard deviations 0.207-0.616) reveals inconsistent temporal understanding, indicating models process pages independently.




RAG Enhancement Analysis. To investigate whether external knowledge retrieval could mitigate these limitations, we evaluated models with and without retrieval-augmented generation (RAG). While RAG reduces complete failures (score 0) from  70% to  40% for models like Qwen2.5-VL-7B, high-quality responses (scores 4-5) remain extremely rare across all models. This demonstrates that temporal reasoning failures persist even with external knowledge augmentation, confirming that the core limitations stem from architectural inability to process discrete temporal structures rather than knowledge gaps.




These findings demonstrate that current VLMs cannot effectively process the discrete temporal modality defining comics as a unique narrative medium.






4.7 Novel Narrative Evaluation Methodology



To comprehensively assess VLM narrative generation quality, we introduce a dual-framework evaluation system building upon prior work (SCORE [37], AIStorySimilarity [7]) but with several key innovations. Unlike binary or pass/fail approaches, we introduce proportional penalty systems, minimum score thresholds, and state-based incremental evaluation, enabling fine-grained differentiation of narrative quality. We systematically evaluate four core narrative dimensions on a 0-100 scale: Character Development, Plot Structure, Setting/Atmosphere, and Thematic Coherence. Score ranges provide clear quality differentiation from 90-100 (Exceptional) to 0-9 (Completely inadequate), e
  - rev_ev_936300dff3e14341a8175378 · wrk_f02794d52796bc33766fac5b · parsed_4047656dd2af3b22119ef303 [32000, 40000): nabling fine-grained comparison between models and revealing performance gradients invisible to binary evaluation systems. This represents the first penalty and score-based state metric for narrative quality assessment.






4.8 Narrative Coherence Breakdown



We conducted comprehensive narrative analysis using SCORE (Story Coherence and Retrieval Enhancement) framework and strict narrative similarity analysis. Table 6 presents OVIS2-16B evaluation results across all three tasks using our brutal narrative analyzer with penalties for narrative inconsistencies as parameterized in the framework.




Table 6: Best narrative evaluation achieved by Ovis2-16B. Higher values indicate better performance except for StdDev (↓).




Task	
Overall↑	
Character↑	
Plot↑	
Setting↑	
Best↑	
Worst↑	
StdDev↓	




Task 1	
28.36	
31.27	
27.27	
20.64	
31.25	
19.50	
3.44	


Task 2	
28.34	
32.00	
28.00	
19.09	
31.25	
27.50	
1.53	


Task 3	
28.70	
32.00	
28.00	
21.64	
31.25	
25.00	
2.44	


Average	
28.47	
31.76	
27.76	
20.46	
31.25	
24.00	
2.47	







Results reveal systematic narrative failures across all dimensions. With average overall score of 28.47/100, OVIS2-16B demonstrates fundamental limitations in constructing coherent long-form narratives. Character development (31.76/100) marginally outperforms plot construction (27.76/100), while setting development shows severe deficiencies (20.46/100). These findings confirm the discrete temporal processing bottleneck identified earlier. SCORE framework evaluation reveals VLMs process manga pages as isolated units rather than unified temporal narrative elements. Consistently low scores indicate current VLMs lack architectural components for maintaining narrative coherence across extended sequential contexts.




Narrative Depth Penalties. Our strict analyzer applies harsh penalties for insufficient story development. Observed scores reflect both poor narrative quality and fundamental inability to generate content with sufficient depth for meaningful story construction. This aligns with character attribution findings, suggesting VLMs struggle with hierarchical binding across multiple temporal contexts—a core manga understanding requirement.








5 Conclusion



We present Re:Verse, a comprehensive benchmark for evaluating VLMs on manga narrative understanding. Through systematic analysis across story synthesis, character grounding, and temporal reasoning, we demonstrate that current VLMs face fundamental challenges in processing the discrete temporal structure of visual narratives.




5.1 Key Contributions



Novel Benchmark Design. We introduce Re:Verse, the first benchmark for chapter-length manga narrative understanding. Unlike existing benchmarks focusing on isolated panels, Re:Verse features 308 annotated pages from 11 chapters with aligned narrative text, enabling systematic evaluation of long-form story comprehension.




Comprehensive Evaluation. We conduct extensive evaluation of 8 SOTA opensource VLMs across story synthesis, visual-textual integration, and temporal reasoning.




Identification of Fundamental Limitations. We identify three critical bottlenecks: (i) character consistency failures with 3-10x gaps in named entity recognition, (ii) visual-textual integration bottlenecks with F1 scores below 0.34, and (iii) temporal reasoning degradation with 28.5% accuracy on sequential understanding tasks.




Novel Evaluation Methodology. We introduce the first penalty and score-based state metric for narrative quality assessment, building upon SCORE [37] and AIStorySimilarity [7] frameworks. Our dual-framework system provides quantitative differentiation between poor-quality outputs rather than binary assessment.




Quantification of the Inferent Gap. First quantitative evidence for the inferent gap problem through intermediate-page prediction, showing models paradoxically perform better on 3-missing-page than 2-missing-page scenarios.






5.2 Impact and Future Directions



The systematic temporal reasoning degradation demonstrates models lack discrete temporal processing mechanisms necessary for narrative understanding. The Re:Verse benchmark provides a foundation for future research in sequential visual narrative understanding, extending beyond comics to other visual storytelling forms.




Broader Impact. This work represents a significant step towards enabling contextual understanding of manga and comics—culturally significant visual media that have been underserved by the vision community. Our benchmark enables development of context-aware applications for digital humanities research, creative assistance, and educational tools that may meaningfully engage with visual narratives.




* Re:Verse will be distributed under the CC BY-NC 4.0 license, permitting use for strictly non-commercial purposes. Access will be conditioned on explicit and mandatory acceptance of the license terms via a permission gate.








6 Limitations



While Re:Verse establishes a new frontier, primary constraint is the scarcity of source material, given the high degree of narrative alignment between the Re:Zero manga and its light novel, the labor-intensive process required to create a high-fidelity dataset, ensures quality but limits its scale.

 








References



      
[1]

Kiyoharu Aizawa, Azuma Fujimoto, Atsushi Otsubo, Toru Ogawa, Yusuke Matsui,
Koki Tsubota, and Hikaru Ikuta.


Building a manga dataset “manga109” with annotations for
multimedia applications.


IEEE MultiMedia, 27(2):8–18, 2020.



      
[2]

Jeonghun Baek, Yusuke Matsui, and Kiyoharu Aizawa.


Coo: Comic onomatopoeia dataset for recognizing arbitrary or
truncated texts, 2022.



      
[3]

Jeonghun Baek, Kazuki Egashira, Shota Onohara, Atsuyuki Miyai, Yuki Imajuku,
Hikaru Ikuta, and Kiyoharu Aizawa.


Mangavqa and mangalmm: A benchmark and specialized model for
multimodal manga understanding, 2025.



      
[4]

Jinze Bai, Shuai Bai, Shusheng Yang, Shijie Wang, Sinan Tan, Peng Wang, Junyang
Lin, Chang Zhou, and Jingren Zhou.


Qwen-vl: A versatile vision-language model for understanding,
localization, text reading, and beyond.


arXiv preprint arXiv:2308.12966, 2023.



      
[5]

Christopher Cater and Mark Riedl.


Fabula entropy indexing: Objective measures of story coherence.


arXiv preprint arXiv:2104.07472, 2021.



      
[6]

Cyril Chhun, Pierre Colombo, Chloé Clavel, and Fabian M. Suchanek.


Of human criteria and automatic metrics: A benchmark of the
evaluation of story generation, 2022.



      
[7]

Jon Chun.


Aistorysimilarity: Quantifying story similarity using narrative for
search, ip infringement, and guided creativity.


In Proceedings of the 28th Conference on Computational Natural
Language Learning (CoNLL), pages 161–177, Miami, FL, USA, 2024. Association
for Computational Linguistics.



      
[8]

Neil Cohn.


The visual language of comics: Introduction to the structure
and cognition of sequential images.


Bloomsbury Publishing, 2013.



      
[9]

Neil Cohn, Martin Paczynski, Ray Jackendoff, Phillip J Holcomb, and Gina R
Kuperberg.


(pea)nuts and bolts of visual narrative: Structure and meaning in
sequential image comprehension.


Cognitive science, 36(6):1084–1112, 2012.



      
[10]

Clément Guérin, Christophe Rigaud, Antoine Mercier, Farid
Ammar-Boudjelal, Karell Bertet, Alain Bouju, Jean-Christophe Burie, Georges
Louis, Jean-Marc Ogier, and Arnaud Revel.


ebdtheque: a representative database of comics.


In Proceedings of the 12th International Conference on Document
Analysis and Recognition (ICDAR), pages 1145–1149, 2013.



      
[11]

Hongcheng Guo, Boyang Wang, Jiaqi Bai, Jiaheng Liu, Jian Yang, and Zhoujun Li.


M2c: Towards automatic multimodal manga complement.


arXiv preprint arXiv:2310.17130, 2023.



      
[12]

Hikaru Ikuta, Leslie Wöhler, and Kiyoharu Aizawa.


Mangaub: A manga understanding benchmark for large multimodal models,
2024.



      
[13]

Mohit Iyyer, Varun Manjunatha, Anupam Guha, Y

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
- 被拒绝证据：card_45dd7831c7988179d050b87b: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_af0e4b28731b73e0e009ecbf: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_bd07c4c5094d03dbb196e524: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- 被拒绝证据：card_c5538ad504d3b8c2ba4d2a12: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 4 次、失败 0 次、未执行 0 项、部分成功 1 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项、部分成功 3 次。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-3：已记录检索执行：arxiv 成功 5 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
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

- card_45dd7831c7988179d050b87b：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_af0e4b28731b73e0e009ecbf：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 2：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 2：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_bd07c4c5094d03dbb196e524：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors
- card_c5538ad504d3b8c2ba4d2a12：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：title, authors, year; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- On the Explanation of Machine Learning Predictions in Clinical Gait Analysis：[https://arxiv.org/pdf/1912.07737](https://arxiv.org/pdf/1912.07737)
- Re:Verse -- Can Your VLM Read a Manga?：[https://arxiv.org/pdf/2508.08508](https://arxiv.org/pdf/2508.08508)
- Do Retrieval Ranking Models Capture Event Order? A Study of Timeline-Constrained Retrieval：[https://arxiv.org/pdf/2611.04343](https://arxiv.org/pdf/2611.04343)
- TRACE: Trustworthy Reasoning from Acoustic Cues and Evidence：[https://arxiv.org/pdf/2610.26894](https://arxiv.org/pdf/2610.26894)
- Superposition of dynamics, indefinite causal order, and quantum histories：[https://arxiv.org/pdf/2608.16694](https://arxiv.org/pdf/2608.16694)
- TOC-Bench: A Temporal Object Consistency Benchmark for Video Large Language Models：[https://arxiv.org/pdf/2605.09904](https://arxiv.org/pdf/2605.09904)
- HiMu: Hierarchical Multimodal Frame Selection for Long Video Question Answering：[https://arxiv.org/pdf/2603.18558](https://arxiv.org/pdf/2603.18558)
- LexTime: A Benchmark for Temporal Ordering of Legal Events：[https://arxiv.org/pdf/2506.04041](https://arxiv.org/pdf/2506.04041)
- STAGE: Tool for Automated Extraction of Semantic Time Cues to Enrich Neural Temporal Ordering Models：[https://arxiv.org/pdf/2105.07314](https://arxiv.org/pdf/2105.07314)
- Deep Persona: A Psychologically Grounded Architecture and Evaluation Framework for Role-Playing Agents and Simulations：[https://arxiv.org/pdf/2609.22255](https://arxiv.org/pdf/2609.22255)
- Trallie: from Free-Form Text to Structured Data with LLMs：[https://arxiv.org/pdf/2611.30773](https://arxiv.org/pdf/2611.30773)
- Odor Maps from the LLM-derived similarity scores：[https://arxiv.org/pdf/2604.20310](https://arxiv.org/pdf/2604.20310)
- DREAM: LLM-based Dynamic Role-playing via Event-Aware Memory Graph：[https://arxiv.org/pdf/2608.05170](https://arxiv.org/pdf/2608.05170)
- Type-Balanced Contextual Learning for Incremental Named Entity Recognition：[https://arxiv.org/pdf/2608.31038](https://arxiv.org/pdf/2608.31038)
- RMTBench: Benchmarking LLMs Through Multi-Turn User-Centric Role-Playing：[https://arxiv.org/pdf/2507.20352](https://arxiv.org/pdf/2507.20352)
- Schema-Guided Hierarchical Information Extraction and Semantic Evaluation Using Generative AI：[https://arxiv.org/pdf/2608.06167](https://arxiv.org/pdf/2608.06167)
- TaleForge: Interactive Multimodal System for Personalized Story Creation：[https://arxiv.org/pdf/2506.21832](https://arxiv.org/pdf/2506.21832)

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
