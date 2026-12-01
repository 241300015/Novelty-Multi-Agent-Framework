# 科技查新报告

## 项目信息

| 项目 | 内容 |
| --- | --- |
| 项目名称 | 1 INTRODUCTION |
| 英文名称 | — |
| 报告生成时间 | 2026-11-30T05:54:29+00:00 |
| 材料所属时间 | 2026-11-30T05:33:30+00:00 至 2026-11-30T05:54:28+00:00 |
| 查新范围 | 论文相关技术领域 |

材料所属时间为本次查新运行开始至报告输入封存的时间区间，不代表文献发表时间。
重新编译会更新报告生成时间，材料所属时间保持不变。

---

## 一、查新目的

# N-BEATS: NEURAL BASIS EXPANSION ANALYSIS FOR INTERPRETABLE TIME SERIES FORECASTING
Boris N. Oreshkin
Element AI
boris.oreshkin@gmail.com
Nicolas Chapados Element AI chapados@elementai.com
Dmitri Carpov
Element AI
dmitri.carpov@elementai.com
Yoshua Bengio
Mila
yoshua.bengio@mila.quebec
## ABSTRACT
We focus on solving the univariate times series point forecasting problem using deep learning. We propose a deep neural architecture based on backward and forward residual links and a very deep stack of fully-connected layers. The architecture has a number of desirable properties, being interpretable, applicable without modification to a wide array of target domains, and fast to train. We test the proposed architecture on several well-known datasets, including M3, M4 and TOURISM competition datasets containing time series from diverse domains. We demonstrate state-of-the-art performance for two configurations of N-BEATS for all the datasets, improving forecast accuracy by 11% over a statistical benchmark and by 3% over last year’s winner of the M4 competition, a domain-adjusted hand-crafted hybrid between neural network and statistical time series models. The first configuration of our m

---

## 二、项目科学技术要点

- 提出基于双向残差连接的层级堆叠架构：每个全连接块分别预测前向预测系数与后向回溯系数，后向分支从输入中扣除可近似部分以形成后续块的残差输入，前向分支则将各块的部分预测逐级汇总为最终预测。
- 提出通过在堆栈级约束基函数实现可解释预测分解：将趋势堆栈置于季节性堆栈之前，趋势分支以低阶多项式基生成预测，季节性分支以傅里叶正弦、余弦基生成预测；结合双重残差连接，使趋势回溯分量先从输入中移除，并分别输出趋势与季节性部分预测。

### 论文输入与解析状态

| 项目 | 落盘记录 |
| --- | --- |
| 论文 ID | p1-s05-r1-01 |
| 输入来源 | mineru |
| 页数 | 31 |
| 参考文献数量 | 1 |
| 解析警告 | — |
| 全文 | [查看文件](<../paper-input/full.md>) |

---

## 三、查新点

| 序号 | 中文查新点 | 英文查新点 |
| --- | --- | --- |
| NP-1 | 提出基于双向残差连接的层级堆叠架构：每个全连接块分别预测前向预测系数与后向回溯系数，后向分支从输入中扣除可近似部分以形成后续块的残差输入，前向分支则将各块的部分预测逐级汇总为最终预测。 | A hierarchical architecture based on doubly residual connections: each fully connected block predicts forward forecast coefficients and backward backcast coefficients; the backward branch subtracts the approximated portion from the input to form residual inputs for subsequent blocks, while the forward branch hierarchically aggregates block-level partial forecasts into the final forecast. |
| NP-2 | 提出通过在堆栈级约束基函数实现可解释预测分解：将趋势堆栈置于季节性堆栈之前，趋势分支以低阶多项式基生成预测，季节性分支以傅里叶正弦、余弦基生成预测；结合双重残差连接，使趋势回溯分量先从输入中移除，并分别输出趋势与季节性部分预测。 | An interpretable forecast decomposition is obtained by constraining basis functions at the stack level: a trend stack precedes a seasonality stack, with the trend branch forecasting from a low-degree polynomial basis and the seasonality branch from Fourier sine and cosine bases; combined with doubly residual connections, the trend backcast is first removed from the input, and trend and seasonality partial forecasts are output separately. |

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
  - `all:"neural basis expansion analysis" AND (all:"backcast forecast residual network" OR all:"hierarchical time series forecasting")`（arxiv；零命中）
  - `(all:"residual decomposition network" OR all:"residual learning") AND (all:"iterative residual estimation" OR all:"successive residual fitting")`（arxiv；零命中）
  - `all:"time series forecasting" AND (all:"forecast combination" OR all:"ensemble forecasting" OR all:"additive decomposition")`（arxiv；有命中）
- **NP-2**
  - `all:"interpretable time series forecasting" AND (all:"trend stack" OR all:"seasonality stack" OR all:"Fourier basis")`（arxiv；执行失败）
  - `all:"polynomial basis" AND (all:"Fourier basis" OR all:"Fourier features" OR all:"Fourier series")`（arxiv；not_run）
  - `all:"time series decomposition" AND (all:"trend component" OR all:"seasonal component" OR all:"component forecasts")`（arxiv；not_run）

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

记录 1 轮检索计划，生成 8 张原始证据卡；Validator 通过 5 张，报告采用 4 张，拒绝 3 张。

### 6.2 相关文献

### card_bdb85acb6c2c1a4eaba6322e · Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis

- 查新点：NP-1
- 主要贡献：提出面向复杂时间序列集成预测的双重框架：以 LightGBM 代理模型忠实模仿 AutoGluon 预测并支持 SHAP 特征归因，同时通过谱可预测性分析评估预测及解释的可靠性。
- 相关性：0.42
- 置信度：0.97
- 来源：
  - Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis：https://arxiv.org/pdf/2510.08739
    - 引文：Modern time series forecasting increasingly relies on complex ensemble models generated by AutoML systems like AutoGluon, delivering superior accuracy but with significant costs to transparency and interpretability. This paper introduces a comprehensive, dual-approach framework that addresses both the explainability and forecastability challenges in complex time series ensembles. First, we develop a surrogate-based explanation methodology that bridges the accuracy-interpretability gap by training a LightGBM model to faithfully mimic AutoGluon's time series forecasts, enabling stable SHAP-based feature attributions. We rigorously validated this approach through feature injection experiments, demonstrating remarkably high faithfulness between extracted SHAP values and known ground truth
    - 位置：artifact abs_7868082fcab5f6205e730a51 chars:0-795
  - Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis：https://arxiv.org/pdf/2510.08739
    - 引文：effects. Second, we integrated spectral predictability analysis to quantify each series' inherent forecastability. By comparing each time series' spectral predictability to its pure noise benchmarks, we established an objective mechanism to gauge confidence in forecasts and their explanations. Our empirical evaluation on the M5 dataset found that higher spectral predictability strongly correlates not only with improved forecast accuracy but also with higher fidelity between the surrogate and the original forecasting model. These forecastability metrics serve as effective filtering mechanisms and confidence scores, enabling users to calibrate their trust in both the forecasts and their explanations. We further demonstrated that per-item normalization is essential for generating meaningful
    - 位置：artifact abs_7868082fcab5f6205e730a51 chars:796-1594
  - Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis：https://arxiv.org/pdf/2510.08739
    - 引文：SHAP explanations across heterogeneous time series with varying scales. The resulting framework delivers interpretable, instance-level explanations for state-of-the-art ensemble forecasts, while equipping users with forecastability metrics that serve as reliability indicators for both predictions and their explanations.
    - 位置：artifact abs_7868082fcab5f6205e730a51 chars:1595-1916

### card_c231bd6df0f6253b31c0426c · Conformal Expert Pools: Training-Free Probabilistic Time-Series Forecasting Beyond Seasonality

- 查新点：NP-1
- 主要贡献：提出 Conformal Expert Pools（CEP），一种无需训练的概率时间序列预测方法：以多个简单预测器组成预测池，利用其历史预测误差构建预测分布，并针对待预测序列自适应调整预测池和误差。
- 相关性：0.76
- 置信度：0.96
- 来源：
  - Conformal Expert Pools: Training-Free Probabilistic Time-Series Forecasting Beyond Seasonality：10.5281/zenodo.24218238
    - 引文：Conformal Seasonal Pools (CSP) showed that a forecaster with no training at all, built only from past values at the same point in the season and from past forecast errors, significantly outperformed DeepNPTS, Amazon's learned non-parametric forecaster. We propose Conformal Expert Pools (CEP), a training-free successor. CEP replaces the single seasonal-naive forecast by a pool of simple forecasters, builds its predictive distribution from their past forecast errors, and adapts both the pool and the errors to the series being forecast. No model is trained and no parameter is learned across series. On the CSP benchmark of 232 datasets and 24,502 forecast windows, CEP is better than CSP on 78% of datasets by CRPS, on 84% by MSIS and on 83% by Winkler score; on a typical dataset its CRPS is
    - 位置：artifact abs_3ef907cb6951a097eca1d7dd chars:0-796

### card_eb0a076724abb6f191f9cd41 · The Simulacrum: Decision-Theoretic Pretraining for Near-Optimal Time-Series Forecasting and Inference

- 查新点：NP-1
- 主要贡献：提出决策论预训练框架：分析者指定生成世界、数据生成过程分布及目标决策，神经网络通过该世界的分层模拟数据学习相应的近优决策规则，用于对未见时间序列进行零样本预测、参数估计、预测区间构造或模型选择。
- 相关性：0.68
- 置信度：0.94
- 来源：
  - The Simulacrum: Decision-Theoretic Pretraining for Near-Optimal Time-Series Forecasting and Inference：https://arxiv.org/pdf/2606.27711
    - 引文：We introduce a neural network-based framework for learning time series estimators through a process we term decision-theoretic pretraining. Analysts specify a generative world, a distribution over data-generating processes, and a target decision objective. A neural network trained on stratified simulations from this world approximates the corresponding optimal decision rule, yielding a neural estimator that provides forecasts, parameter estimates, predictive intervals, or model-selection for zero-shot inference on previously unseen time series. The joint specification of the generative world and objective enables the estimators to directly approximate process-level, finite-sample properties: near-optimal risk, bias control, minimax performance, and uniform calibration. Our experiments
    - 位置：artifact abs_a22546424c94e15d032039cc chars:0-795
  - The Simulacrum: Decision-Theoretic Pretraining for Near-Optimal Time-Series Forecasting and Inference：https://arxiv.org/pdf/2606.27711
    - 引文：demonstrate that these neural estimators can outperform traditional baselines such as maximum likelihood estimation and model selection via AICc, for the same model structural model classes. Furthermore, even when trained purely on simulations of structural models, they achieve competitive or state-of-the-art forecasting accuracy on major real-world benchmarks, compared with statistical, neural or large pre-trained models. We illustrate the framework by addressing two longstanding challenges: finite-sample bias and miscalibration in AR(p) models, and the forecast combination puzzle. These applications highlight the approach's main advantage: its ability to approximate solutions to analytically intractable or computationally prohibitive time series problems, including complex structural
    - 位置：artifact abs_a22546424c94e15d032039cc chars:796-1592

### card_a532742d8435add99dceee7c · CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting

- 查新点：NP-1
- 主要贡献：提出 CastFlow，一种角色专门化的智能体时间序列预测框架：利用经验记忆引导冻结的 LLM 编排多视角工具以获取证据，再由轻量级专门化 LLM 基于证据推理并改进集成预测先验；并通过监督微调与带可验证奖励的强化学习进行两阶段训练。
- 相关性：0.55
- 置信度：0.98
- 来源：
  - CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting：https://arxiv.org/pdf/2604.27840
    - 引文：Time series forecasting is a fundamental task in temporal data analytics, and large language model (LLM)-based agents offer a promising paradigm through autonomous tool interaction and evidence-grounded reasoning. However, two fundamental challenges remain: how to acquire forecast-relevant evidence through adaptive tool interactions, and how to translate such evidence into accurate numerical predictions. To address these challenges, we propose CastFlow, a role-specialized agentic forecasting framework that bridges general-purpose tool reasoning and specialized temporal forecasting. Specifically, CastFlow introduces an Experience Memory that distills successful tool-use trajectories from training data, guiding a frozen LLM to orchestrate a multi-view toolkit for evidence acquisition. A
    - 位置：artifact abs_a50fec239b47724d0179d22c chars:0-795
  - CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting：https://arxiv.org/pdf/2604.27840
    - 引文：lightweight specialized LLM then performs evidence-grounded temporal reasoning to refine an ensemble forecasting prior. To enhance this capability, we develop a two-stage training strategy combining supervised fine-tuning and reinforcement learning with verifiable rewards, where final forecasting outcomes of the overall workflow guide the optimization of the specialized model. Extensive experiments on ten real-world benchmarks demonstrate that CastFlow outperforms competitive baselines on nine datasets. Our findings highlight the importance of bridging autonomous evidence acquisition and specialized temporal reasoning for accurate and adaptive agentic forecasting. The source code is available at https://github.com/Forever-Pan/CastFlow.
    - 位置：artifact abs_a50fec239b47724d0179d22c chars:796-1541

### 6.3 最终有效证据数量

| 查新点 | 有效证据数 | 状态 |
| --- | ---: | --- |
| NP-1 | 5 | 有证据 |
| NP-2 | 0 | 0 Card |

### 6.4 实际候选审计

| 查新点 | 任务 | 执行状态 | 候选数量 |
| --- | --- | --- | --- |
| NP-1 | T-1 | completed | 8 |
| NP-2 | T-1 | completed | 0 |

### 6.5 读取与材料

| 材料目录 | Work 数量 | 来源记录数量 | 材料数量 |
| --- | --- | --- | --- |
| 检索文献 | 8 | 8 | 16 |
| 原论文参考文献 | 0 | 0 | 0 |

材料落盘不代表已阅读；读取位置见评审产物中的 read_citations、reader_observations 和任务审计附件。

### 6.6 证据构建与 Validator

| 阶段 | 数量／状态 |
| --- | --- |
| 原始构建卡 | 8 |
| Validator 通过卡 | 5 |
| 最终 accepted 卡 | 5 |
| 拒绝记录 | 3 |

| 拒绝卡 | 原因 |
| --- | --- |
| card_ec69ea2f71739ed6a0803bbe | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_b31af8dac44e9c1ad71b06af | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |
| card_9e9f0b8f015a23c311816f48 | validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year |

---

## 七、评审与完整性检查

评审阶段：gate_a_complete。

| 查新点 | 状态 | 裁定 | 理由 | 未完成原因 | 读取引用数 | 核验证据数 |
| --- | --- | --- | --- | --- | --- | --- |
| NP-1 | insufficient_evidence | — | 现有保留卡片均为 unknown：已读材料分别涉及代理预测与解释、预测器池、分层模拟训练的神经网络，以及智能体式证据获取与集成预测；这些材料没有确认目标所述的双向系数生成、回溯残差传递和块级预测求和机制。它们也未提供足以证明这些机制与目标不同的证据。由于关键架构特征尚未核实，且没有任何一篇保留文献的证据能够判断其是否披露完整组合，不能据此作出新颖性裁定。 | budget_exhausted | 0 | 12 |
| NP-2 | insufficient_evidence | — | — | material_unavailable | 0 | 0 |

### 单卡及局部评审

| 卡片 | 执行／汇总状态 | 材料支撑性／历史局部裁定 | 理由 |
| --- | --- | --- | --- |
| card_bdb85acb6c2c1a4eaba6322e | completed | partially_usable | 已读摘要及正文片段可确认该文研究以 LightGBM 代理模型模仿 AutoGluon 时间序列预测，并结合 SHAP 解释与谱可预测性分析；正文还说明了特征工程、逐项标准化、忠实度评估和预测可靠性分析。已读材料未确认全连接块生成前向/后向基展开系数、回溯输出形成残差输入，或块级预测逐级求和的机制；这些片段足以作有限比较，但不能据此推断未读全文的内容。 |
| card_c231bd6df0f6253b31c0426c | completed | partially_usable | 已读材料可确认该文提出 CEP，以简单预测器池及同一序列的历史预测误差构建预测分布，并按序列自适应；文中还说明其无训练、无跨序列学习参数。已读部分未展示全连接块、前向与后向基系数、回溯输出或残差传递及分层求和机制，因此只能用于比较预测池与误差建模等概述层面的内容，不能据此确认所列块级架构特征。 |
| card_eb0a076724abb6f191f9cd41 | completed | partially_usable | 已读材料为该文摘要，足以确认其提出以分层模拟数据训练神经网络、近似决策规则并用于时间序列预测等任务；摘要还提及预测组合问题，但未说明具体网络块结构或预测组合机制。因此可用于比较研究目标与总体框架，不能据此确认所列全连接双向系数生成、回溯残差传递或逐块预测求和机制。 |
| card_a532742d8435add99dceee7c | completed | partially_usable | 已读材料为 CastFlow 的摘要，足以确认其提出以经验记忆引导工具获取证据、再由专门化 LLM 基于证据改进集成预测先验的智能体预测框架；但摘要未说明全连接块的前向/后向基系数、回溯残差传播或块级预测的层级加和机制，因此只能用于框架定位和有限比较，不能确认这些具体架构特征。 |

局部评审不能替代查新点最终裁定；完整特征比较及原文核验引用见评审附件。

### 采用与校验状态

| 查新点 | 选择状态 | Gate A | 弃用卡（仅审计） |
| --- | --- | --- | --- |
| NP-1 | complete | passed | — |
| NP-2 | unavailable | passed | — |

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
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；doi_org: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；crossref: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；datacite: 当前元数据核验未找到该文献 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：authors | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；返回 DOI 与待核对 DOI 不一致 | partial | none |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.no_match | 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献 | incomplete | manual |
| validate_evidence | NP-1；T-1 | validator.metadata.identity_mismatch | 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year | incomplete | manual |
| reviewer.model | NP-1；— | harness.budget_exhausted | Reviewer execution incomplete | incomplete | stop |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.network | arXiv request failed; no raw material registered. | incomplete | retry_request |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| — | —；— | provider.response.contract_invalid | Supplementary image unavailable; raw HTML was retained. | incomplete | change_provider |
| provider.request | NP-2；T-1 | provider.unknown | Provider failed for an unclassified reason; no search result was established. | incomplete | manual |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | retrieval.query.skipped_after_failure | Query was not executed after an observed source or budget boundary. | incomplete | research_gap |
| — | NP-2；T-1 | execution.unknown | A tool operation failed; successful observations from this task remain available. | incomplete | manual |
| — | NP-2；— | evidence.missing | Task-level supplement trigger: evidence.missing; no novelty verdict is implied. | incomplete | research_gap |

### 局部恢复决策

未记录；不能据此认定已执行或已通过。

错误和恢复建议不等于已执行纠错或复核通过；构建补正结果见对应任务审计附件。

---

## 九、任务级补检

| 轮次 | 查新点 | 触发码 | 动作 | 规划状态 | 新增任务 | 原因 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | NP-2 | evidence.missing | stop | not_requested | — | Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding. |

补检规划完成不等于任务执行成功；实际执行情况见检索结果和候选审计。

---

## 十、查新结论

### NP-1 · 文献比较评审预算已耗尽，尚不能作出新颖性判断

提出基于双向残差连接的层级堆叠架构：每个全连接块分别预测前向预测系数与后向回溯系数，后向分支从输入中扣除可近似部分以形成后续块的残差输入，前向分支则将各块的部分预测逐级汇总为最终预测。

**Reviewer 裁定：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**裁定理由：** 现有保留卡片均为 unknown：已读材料分别涉及代理预测与解释、预测器池、分层模拟训练的神经网络，以及智能体式证据获取与集成预测；这些材料没有确认目标所述的双向系数生成、回溯残差传递和块级预测求和机制。它们也未提供足以证明这些机制与目标不同的证据。由于关键架构特征尚未核实，且没有任何一篇保留文献的证据能够判断其是否披露完整组合，不能据此作出新颖性裁定。  
**置信度：** 0.98  
**报告摘要：** 现有材料涉及代理模型解释集成预测、预测器池组合、分层模拟训练神经网络及智能体式预测等时间序列方法。核验内容未能确认这些文献是否披露本查新点所述全连接块生成前向与后向系数、回溯残差传递及块级预测求和的完整架构，也不足以证明其与该架构存在实质差异。因此目前尚不能作出新颖性裁定。  
**未完成原因：** 文献比较评审预算已耗尽，尚不能作出新颖性判断  
**高度相关 Work：**
  - wrk_db8974e4b09b351ae0b6b73f：已读摘要及正文片段可确认该文研究以 LightGBM 代理模型模仿 AutoGluon 时间序列预测，并结合 SHAP 解释与谱可预测性分析；正文还说明了特征工程、逐项标准化、忠实度评估和预测可靠性分析。已读材料未确认全连接块生成前向/后向基展开系数、回溯输出形成残差输入，或块级预测逐级求和的机制；这些片段足以作有限比较，但不能据此推断未读全文的内容。
F1：已读摘要和方法片段说明该文采用 LightGBM 代理模型及特征工程，但没有说明基本块通过多层全连接网络生成前向、后向基展开系数，也未说明对应基层映射为预测与回溯输出；因此该机制及必要条件无法确认。
F2：已读材料描述代理预测、SHAP 解释及预测可靠性分析，没有说明后续块以输入减去回溯估计形成残差，也没有说明块级部分预测相加或在堆栈、网络层级汇总；故该特征关系不足以判断。 (cards: card_bdb85acb6c2c1a4eaba6322e)
  - wrk_774fc2265c49265fe1662d0e：已读材料可确认该文提出 CEP，以简单预测器池及同一序列的历史预测误差构建预测分布，并按序列自适应；文中还说明其无训练、无跨序列学习参数。已读部分未展示全连接块、前向与后向基系数、回溯输出或残差传递及分层求和机制，因此只能用于比较预测池与误差建模等概述层面的内容，不能据此确认所列块级架构特征。
F1：已读摘要及方法概述说明 CEP 使用简单预测器池、历史误差和固定设置，但未说明多层全连接网络生成前向与后向基展开系数，也未说明对应基层映射为预测和回溯输出；这些必要机制无法确认。
F2：已读材料描述的是预测器池及其历史误差形成预测分布，没有展示块间以回溯估计相减形成残差输入，也没有说明块级部分预测相加或堆栈、网络层级汇总；现有内容不足以判断这些机制。 (cards: card_c231bd6df0f6253b31c0426c)
  - wrk_b78e88afc930540767aa979a：已读材料为该文摘要，足以确认其提出以分层模拟数据训练神经网络、近似决策规则并用于时间序列预测等任务；摘要还提及预测组合问题，但未说明具体网络块结构或预测组合机制。因此可用于比较研究目标与总体框架，不能据此确认所列全连接双向系数生成、回溯残差传递或逐块预测求和机制。
F1：摘要说明该文以分层模拟训练神经网络来近似决策规则，但没有交代基本块是否使用多层全连接网络生成前向、后向基展开系数，也未说明对应基层映射；这些机制无法由摘要确认。
F2：摘要提及预测任务及预测组合问题，但未说明后续块输入如何由回溯估计形成残差，也未说明块级部分预测是否相加或在堆栈、网络层级汇总；具体机制仍无法判断。 (cards: card_eb0a076724abb6f191f9cd41)
  - wrk_28e95ab081145e47147b46a5：已读材料为 CastFlow 的摘要，足以确认其提出以经验记忆引导工具获取证据、再由专门化 LLM 基于证据改进集成预测先验的智能体预测框架；但摘要未说明全连接块的前向/后向基系数、回溯残差传播或块级预测的层级加和机制，因此只能用于框架定位和有限比较，不能确认这些具体架构特征。
F1：摘要说明 CastFlow 由工具编排获取证据，并由专门化 LLM 改进集成预测先验；未说明基本块采用多层全连接网络生成前向与后向基展开系数，也未说明对应基层映射为预测和回溯输出，故无法确认该特征。
F2：摘要提及改进集成预测先验，但未说明后续块以输入减去回溯估计形成残差，也未说明块级部分预测在堆栈或网络层级相加；因此无法确认该特征，摘要不足以判断全文是否包含相关机制。 (cards: card_a532742d8435add99dceee7c)

**原文核验证据：**
  - rev_ev_9d86e872462e277544dd0060 · wrk_db8974e4b09b351ae0b6b73f · parsed_16ac2bef8ebc871711639592 [0, 8000): 
Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis



Yikai Zhao

Affiliation: AWS Supply Chain

Email: yikai@amazon.com

  
Jiekai Ma

Affiliation: AWS Supply Chain

Email: jiekal@amazon.com



Abstract

    
Modern time series forecasting increasingly relies on complex ensemble models generated by AutoML systems like AutoGluon, delivering superior accuracy but with significant costs to transparency and interpretability. This paper introduces a comprehensive, dual-approach framework that addresses both the explainability and forecastability challenges in complex time series ensembles.
First, we develop a surrogate-based explanation methodology that bridges the accuracy-interpretability gap by training a LightGBM model to faithfully mimic AutoGluon’s time series forecasts, enabling stable SHAP-based feature attributions. We rigorously validated this approach through feature injection experiments, demonstrating remarkably high faithfulness between extracted SHAP values and known ground truth effects.
Second, we integrated spectral predictability analysis to quantify each series’ inherent forecastability. By comparing each time series’ spectral predictability to its pure noise benchmarks, we established an objective mechanism to gauge confidence in forecasts and their explanations. Our empirical evaluation on the M5 dataset found that higher spectral predictability strongly correlates not only with improved forecast accuracy but also with higher fidelity between the surrogate and the original forecasting model. These forecastability metrics serve as effective filtering mechanisms and confidence scores, enabling users to calibrate their trust in both the forecasts and their explanations. We further demonstrated that per-item normalization is essential for generating meaningful SHAP explanations across heterogeneous time series with varying scales.
The resulting framework delivers interpretable, instance-level explanations for state-of-the-art ensemble forecasts, while equipping users with forecastability metrics that serve as reliability indicators for both predictions and their explanations.

  



     
     
    

A Preprint






	





  



1 Introduction



Time series forecasting is a cornerstone of decision-making across numerous sectors, including demand planning, financial prediction, resource management, and climate modeling. The pursuit of higher predictive accuracy has driven the development of sophisticated machine learning (ML) models, particularly complex ensemble models often generated by Automated Machine Learning (AutoML) frameworks. These ensembles, which combine the strengths of diverse forecasting techniques, have demonstrated significant improvements in predictive performance (Erickson et al., 2020).




However, the very complexity that fuels this enhanced performance often renders these powerful time series ensemble models opaque "black boxes" (Guidotti et al., 2019). In applications where forecasts inform critical decisions, this lack of transparency can erode trust and hinder the adoption of these advanced models (Guidotti et al., 2019). This paper addresses the specific challenge of explaining forecasts generated by such state-of-the-art time series ensemble models.




As a prominent example of such systems, we consider AutoGluon-TimeSeries (AutoGluon-TS). AutoGluon-TS has demonstrated strong empirical performance across 29 benchmark datasets, outperforming a variety of traditional forecasting models in both point and quantile prediction. In many cases, it even exceeds the performance of the best-in-hindsight ensemble of previous methods (Erickson et al., 2020). The high accuracy of AutoGluon-TS, and indeed many cutting-edge time series ensemble systems, is achieved by creating complex combinations of diverse models. These can include statistical methods (like ARIMA, ETS), deep learning models (like DeepAR), and foundational models (like Chronos). This inherent heterogeneity and multi-layered structure make it exceptionally difficult to apply standard Explainable Artificial Intelligence (XAI) techniques directly and reliably across the entire ensemble (Adadi and Berrada, 2018).




A particular challenge with these complex time series ensembles, as exemplified by AutoGluon-TS, is that their constituent models often require fundamentally different approaches to explanation. This makes it impossible to apply a single explanation method, such as Shapley Additive exPlanations (SHAP), uniformly and meaningfully across all member models. For instance, our preliminary investigations using permutation feature importance directly on an AutoGluon ensemble yielded unstable and inconsistent results in faithfulness tests. This observation aligns with documented limitations of permutation-based methods, which can disrupt the learned relationships between features and the target variable (Hooker and Mentch, 2019).




To overcome these challenges, we propose a surrogate-based explanation methodology. The core idea is to decouple the complex prediction task from the explanation task. We first leverage the power of AutoGluon-TS to train a high-performance forecasting ensemble, treating it as a black box  f_{AG} . We then train a simpler, inherently more interpretable model – specifically, LightGBM – to act as a surrogate, aiming to accurately mimic the point forecasts generated by the AutoGluon-TS. Once this surrogate model,  f_{LGBM} , achieves high fidelity in replicating  f_{AG} ’s predictions, we can apply well-established and efficient explanation techniques to it. Additionally, our approach incorporates complementary techniques, such as forecastability analysis, to provide a more robust framework for interpreting complex forecasts and assessing their reliability.




A critical consideration often overlooked in forecast explainability is the inherent forecastability of the time series being analyzed. Explanations derived from models attempting to predict inherently unpredictable or chaotic data may themselves be misleading or unreliable, regardless of the sophistication of the explanation technique. This creates a fundamental challenge: without assessing the intrinsic predictability of the underlying data, users may place unwarranted confidence in explanations of forecasts that are essentially unpredictable. Our framework addresses this challenge by integrating forecastability analysis with model explanations, providing users with critical context about when to trust both forecasts and their explanations. This integration is particularly valuable in business environments where heterogeneous time series with varying levels of predictability must be processed and interpreted efficiently.




The main contributions of this paper are:





• 

Validation of a surrogate model approach (LightGBM+TreeSHAP) for explaining complex AutoML time series forecasts (e.g., AutoGluon-TS).




• 

Quantitative evaluation of surrogate explanation faithfulness using feature injection, showing high correlation with known ground truth effects.




• 

Integration of spectral predictability and a filter mechanism by comparing it to its white noise benchmarks




• 

Highlighting the necessity and providing a method for per-item normalization enabling comparable SHAP explanations on heterogeneous series.








This work aims to offer a practical, validated approach for presenting trustworthy insights into the forecasts of sophisticated ensemble time series models.






2 Related Work



This section reviews existing work relevant to explaining time series forecasts, focusing on techniques applicable to surrogate modeling, per-item normalization, and forecastability analysis.




2.1 Surrogate Models for XAI



Surrogate modeling is a practical technique for model-agnostic explainability where an interpretable model (e.g., LightGBM) is trained to mimic a complex black-bo
  - rev_ev_cf8fae5f4c1c46199210536a · wrk_db8974e4b09b351ae0b6b73f · parsed_16ac2bef8ebc871711639592 [8000, 16000): x system’s input-output behavior (Guidotti et al., 2019; Antic and Mihajlovic, 2021). This widely applicable technique continues to be adapted for specific domains, including time series forecasting (Raykar et al., 2023), offering valuable simplified global insights into the black box and enhancing comprehension (Antic and Mihajlovic, 2021). Harnessing these benefits critically hinges on ensuring high fidelity: the surrogate must accurately replicate the original model’s predictions, as explanations lack meaning otherwise (Rudin, 2019). Fortunately, fidelity is a quantifiable and verifiable metric, making trustworthy explanation via surrogates a manageable goal rather than an insurmountable barrier. While inherently interpretable models remain ideal (Rudin, 2019), surrogates provide an essential bridge when state-of-the-art accuracy necessitates a black-box approach but practical deployment requires understanding its behavior. Consequently, when implemented with rigorous fidelity validation, surrogate modeling offers a robust and highly valuable methodology for practical XAI.




This study adopted LightGBM as the surrogate model, a decision underpinned by two key factors: its consistently demonstrated high performance in forecasting accuracy (e.g., (Ke et al., 2017)) and its inherent tree-based architecture. This structural characteristic is particularly advantageous as it integrates seamlessly with the efficient TreeSHAP algorithm for the calculation of SHAP values (Lundberg et al., 2020).






2.2 Per-Item Normalization for Time Series Explainability



Per-item normalization is crucial for meaningful time series explainability, particularly with heterogeneous scales common in business forecasting (Molnar, 2022). Real-world applications often involve series with vastly different magnitudes, and without normalization, methods like SHAP generate feature attributions biased by absolute scale (Lundberg and Lee, 2017).




This scale-dependency fundamentally distorts local explanations across items when applied to unnormalized heterogeneous series. The core issue stems from the SHAP base value ( \phi_{0} ), which typically represents the average model prediction across the mixed-scale background data. This global  \phi_{0}  thus becomes unrepresentative for any specific item whose scale deviates significantly from this overall average. Consequently, the SHAP additivity property ( \hat{y}\approx\phi_{0}+\sum\phi_{j} ) forces the feature contributions ( \sum\phi_{j} ) to absorb this baseline mismatch. In both low- and high-volume cases, individual SHAP values ( \phi_{j} ) are disproportionately scaled primarily to compensate for the inappropriate global baseline, rather than accurately reflecting the true, context-specific marginal impact of features relative to that item’s own scale. This significantly obscures genuine local insights.




Applying per-item normalization (e.g.,  Z -scoring) addresses this by reframing the task to explain relative deviations from an item-specific baseline. This yields equitable, comparable explanations aligned with business focus on relative impacts (Hoffman et al., 2018), aiding workflows like exception handling. Conversely, ignoring normalization risks misleading interpretations and suboptimal decisions, undermining trust (Molnar, 2022), making per-item normalization a fundamental step for reliable explanations supporting business processes.






2.3 Time Series Forecastability Analysis



Real-world business datasets contain heterogeneous time series; some exhibit clear patterns, while others are erratic and resist reliable prediction regardless of model sophistication (Petropoulos et al., 2022). Attempting advanced modeling on inherently unpredictable series sets unrealistic expectations for stakeholders and risks misguided decisions based on a false sense of precision. Identifying those time series with a low forecastability score before modeling is crucial in large-scale environments like supply chains with numerous item-location combinations, including sporadic “long-tail” items, enabling tiered forecasting strategies (Hyndman et al., 2011).




Explanations derived from models attempting to predict inherently chaotic or noisy data may themselves be unreliable (Molnar, 2022). Combining forecastability analysis with model explanations yields a more complete picture: understanding not only feature contributions but also whether the underlying data supports reliable prediction. Recent work has focused on quantitative measures to assess time series forecastability prior to modeling:




Spectral Predictability: The spectral predictability score (Goerg, 2013) is computed as the entropy of the power spectral density after trend removal. This metric provides a model-agnostic assessment of a time series’ intrinsic forecastability.




Benchmarking approaches: Comparing a time series’ forecastability metrics against benchmarks derived from noise patterns with equivalent characteristics (length, sparsity) provides a reference point for assessing whether a series contains meaningful signal or is predominantly noise (Kang et al., 2017). Time series that score below these benchmarks are likely to be inherently unpredictable.




Our work builds on these approaches by integrating spectral predictability analysis with surrogate-based model explanations, creating a comprehensive framework that considers both model behavior and data characteristics when assessing forecast explainability.








3 Methodology



The end-to-end process involves training the complex AutoGluon TS model, engineering relevant and explainable features, training a LightGBM surrogate to mimic the normalized AutoGluon predictions, applying TreeSHAP to the surrogate, evaluate faithfulness of the SHAP values derived from the surrogate model, optionally caliberate the SHAP values to be additive to the AutoGluon’s raw forecasts11
            1
            
            
            
            
            
            
            
          Details on the calibration method are provided in Appendix. and finally provide explanation based on SHAP values. This process could be augmented by forecastability as a filter or confidence score mechanism for the forecasts and explanations.




3.1 Feature Engineering for Explainability



We engineered a distinct feature set ( X_{eng} ) as interpretable input for the LightGBM surrogate model. This set differs from features typically used by complex forecasters like AutoGluon by deliberately limiting extensive lag features (to avoid diluting SHAP explanations) while augmenting with other signals. This comprehensive set comprised: time-based features (week, month, day of week, etc.), key target lags, rolling/expanding window statistics (mean, std dev, skewness, etc.), percentage changes, signal decomposition features (trend, seasonality), and history/age features. These features were chosen to provide interpretable drivers for the explanation model.






3.2 Per-Item Normalization Strategy



Given the wide variation in demand scales in the M5 dataset, applying a consistent normalization scheme per-item is crucial before training the surrogate and calculating SHAP values.




We employ per-item standardization (z-score normalization). For each item  i , we calculate the mean  \mu_{i}  and standard deviation  \sigma_{i}  of its historical demand  y_{i} . The target variable for the surrogate model becomes the normalized AutoGluon forecast:  z_{AG,k}=(\hat{y}_{AG,k}-\mu_{i})/\sigma_{i} . The LightGBM model  f_{LGBM}  is trained to predict  z_{AG,k} . SHAP values  \phi_{k}  are then computed to explain  f_{LGBM}(x_{eng,k})\approx z_{AG,k} . For final interpretation in the original demand units, the SHAP values can be denormalized by multiplying by  \sigma_{i} .






3.3 Faithfulness Evaluation



Faithfulness ensures explanations accurately reflect a model’s reasoning or true feature influence, a critical check beyond 
  - rev_ev_06bbfb7b4542dbbdb2c45c9c · wrk_db8974e4b09b351ae0b6b73f · parsed_16ac2bef8ebc871711639592 [16000, 24000): predictive fidelity (Molnar, 2022; Yeh et al., 2019; Rudin, 2019). Evaluating faithfulness rigorously is challenging due to the typical absence of ground truth explanations for real-world models (Doshi-Velez and Kim, 2017). A key strategy to overcome this, recognized in recent evaluation benchmarks (Li et al., 2023), is the use of synthetic or known ground truths; this principle has been practically applied, for instance, to evaluate anomaly explanations against generated ground truths (Angelov et al., 2023). Our work employs a specific form of this strategy: a feature injection experiment, conceptually illustrated in the Appendix (Table 3). This approach also serves as a practical debugging test and sanity check for explanation reliability (Slack et al., 2022; Adebayo et al., 2018). The method involves introducing a synthetic feature with a known, predefined impact on the target variable, retraining the surrogate model on this modified data, and extracting the explanation (e.g., SHAP values,  \phi_{\textit{injected}} ) for the synthetic feature. Faithfulness is then quantified by comparing the extracted explanation  \phi_{\textit{injected}}  against the known ground truth effect; high correlation indicates the method accurately captures the injected influence (Molnar, 2022).




This technique provides a valuable quantitative faithfulness measure for at least one feature’s effect and serves as a crucial debugging tool (Slack et al., 2022; Doshi-Velez and Kim, 2017). However, its primary limitation is that it mainly validates the explanation for the injected feature’s main effect, potentially not fully capturing faithfulness regarding complex interactions among the original features (Slack et al., 2022; Molnar, 2022; Yeh et al., 2019). Despite this, positive results build confidence and provide an important sanity check, aligning with established principles for evaluating XAI against known or synthetic truths (Li et al., 2023; Angelov et al., 2023).






3.4 Forecastability Analysis Implementation



To provide context for forecast and explanation reliability, we quantified the intrinsic predictability of each time series using the Spectral Predictability (SP) approach, assessing both its average level and its stability over time.




1. Preprocessing: Each series was preprocessed by removing leading zeros, yielding processed series  y^{\prime}_{i}  with effective length  L_{i} . The effective length  L_{i}  will be at least 4 times of prediction length based for the forecasting purpose.




2. Average SP & Benchmark Comparison: The overall SP score,  SP_{i} , was computed for each processed series  y^{\prime}_{i} . To account for SP’s length dependency, this score was compared against a length-specific pure noise benchmark,  SP_{noise}(L_{i}) . Series with  SP_{i}  near or below this benchmark were flagged, suggesting predictability close to random noise.








4 Results



This section presents and discusses the results from our experiments to evaluate the proposed framework. The experiments were developed using the M5 Forecasting Competition dataset22
            2
            
            
            
            
            
            
            
          Dataset available at: https://www.kaggle.com/competitions/m5-forecasting-accuracy/data, a real-world hierarchical collection featuring daily sales data from Walmart stores. This dataset spans 1,941 days and encompasses multiple organizational levels, including 10 stores, 7 departments, and 3 categories, tracking a total of 3,049 unique items. To determine the most appropriate forecasting level for our experiments, we conducted the spectral predictability analysis across different hierarchical levels, summarized in the Appendix (Table 1). This analysis indicated that the store-department level (70 time series) provided a strong balance of aggregation and inherent forecastability (approximately 94% of series deemed forecastable), leading us to select this granularity.
Our study focuses on this subset of 70 store-department daily demand time series. An initial exploration revealed significant heterogeneity in demand scales across different store-department combinations, with mean daily demand varying considerably. This observation strongly motivated the need for a per-item (per-series) normalization strategy before modeling and explanation.
For our experimental setup, we utilized the first 1,913 days of data as the training set and performed forecasting for the subsequent 28-day horizon. The actual data from days 1,914 to 1,941 (inclusive) served as the test set for forecast accuracy validation and explanation analysis.




4.1 Surrogate Model Fidelity



We first assessed the fidelity of a LightGBM surrogate in approximating the normalized point forecasts produced by the high-performing AutoGluon ensemble. Fidelity was quantified by comparing predictions from both models on the test set using per-series metrics, including mean absolute error (MAE), mean absolute percentage error (MAPE), and root mean squared error (RMSE). Figure 1 illustrates a good alignment, with predicted values tightly clustered around the identity line. This high fidelity enables the use of the complex AutoGluon model for accurate forecasting, while facilitating post hoc interpretability via TreeSHAP applied to the computationally efficient LightGBM surrogate. This fidelity check is a first sanity check for such XAI system.



 Refer to caption 
Figure 1: Prediction Alignment between AutoGluon Model and Surrogate Model




4.2 Surrogate Model Faithfulness



To further validate the reliability of the generated explanations, we evaluated explanation faithfulness through a feature injection experiment. This evaluation compared the denormalized SHAP values derived from the surrogate model for an injected feature ( \phi_{price} ) against its known ground truth effect. The results demonstrated high faithfulness, with a Pearson correlation coefficient of 0.961 between the extracted SHAP values and the ground truth impacts. Figure 2 visually reinforces this result, showing a strong positive linear relationship. This high correlation validates faithfulness by confirming that the SHAP values correctly track the direction and relative magnitude of the known influence, even if the absolute scales on the plot differ due to the specific ground truth construction artifact. This evidence substantiates that the surrogate + SHAP framework can accurately recover the influence of individual features when the true effects are known, thereby reinforcing the trustworthiness of the explanations regarding feature effects. Nonetheless, as noted in prior discussions on the limitations of faithfulness evaluation, the reliable attribution of interaction effects remains an unresolved challenge. As such, generalizing the observed faithfulness from the injected feature’s main effect to all original features warrants caution.



 Refer to caption 
Figure 2: SHAP Faithfullness Validation by Price Effects




4.3 Necessity of Per-item Normalization



Our experiments empirically validated the critical necessity of per-item normalization discussed previously. For example, consider the items whose average demand varies by orders of magnitude, as shown by example items in the Appendix (Table 2).
As visually demonstrated for a low-volume item in the Appendix (Figure 4), applying SHAP without normalization results in distorted explanations. The large global base value forces compensatory SHAP values that obscure the true local feature impacts relative to the item’s specific scale. In contrast, the results confirmed that per-item normalization yields explanations reflecting relative feature importance against an appropriate item-specific baseline, enabling meaningful interpretation and comparison across series with differing scales.






4.4 Forecastability Analysis



Beyond evaluating fidelity and faithfulness, we further analyzed relationship betwe
  - rev_ev_ea304199d4bcc6aa2f9da5a7 · wrk_db8974e4b09b351ae0b6b73f · parsed_16ac2bef8ebc871711639592 [24000, 32000): en forecastability and forecast accuracy and surrogate model fidelity. These results underscore the critical role of data properties in both generating reliable forecasts and interpreting model explanations.




Our analysis revealed strong positive correlations between average spectral predictability and both AutoGluon-TS forecast accuracy (Figure 3) and surrogate model fidelity (Figure 5 in the Appendix). This demonstrates that time series with more regular, predictable patterns not only yield more accurate forecasts but also enable more faithful mimicry by the surrogate model. The relationship becomes particularly evident at the lower end of the spectrum—both accuracy and fidelity deteriorate significantly for series with spectral predictability approaching or below the pure noise baseline. These findings highlight the practical value of spectral predictability as a diagnostic metric, offering a reliable mechanism to filter potentially problematic series or flag when explanations are generated for forecasts that may be inherently compromised by the unpredictable nature of the underlying data.





 Refer to caption 


Figure 3: AutoGluon Forecast Accuracy vs. Average Spectral Predictability. Left: using  R^{2}  metric. Right: using MAPE metric.

Note: The vertical line indicates the average spectral predictability score for pure noise, serving as a benchmark for randomness.





4.4.1 Case Examples: High vs. Low Forecastability



To illustrate the practical implications of forecastability, we examine two contrasting case studies, comparing the alignment of AutoGluon forecasts, surrogate model forecasts, and actual demand.




Illustrative case studies, detailed in the Appendix (Section D), contrast a high-forecastability series (HOUSEHOLD_1 at CA_3, Appendix Figure 7) with a low-forecastability one (HOBBIES_2 at TX_1, Appendix Figure 9). The high-forecastability example demonstrates close tracking between actual demand, AutoGluon-TS predictions, and surrogate forecasts, indicating high forecast accuracy and surrogate fidelity. In contrast, the low-forecastability example exhibits poorer accuracy for both models and noticeable divergence between the AutoGluon-TS and surrogate predictions, signifying lower fidelity. These cases visually confirm that higher intrinsic data predictability (context in Appendix Figures 6 and 8) supports both better forecast performance and more faithful surrogate model replication.




These examples visually reinforce the link between a time series’ intrinsic forecastability and the performance achievable by both complex forecasting models and the surrogate models intended to explain them. High forecastability correlates positively with both forecast accuracy and surrogate fidelity, whereas low forecastability often leads to reduced performance on both fronts, highlighting the importance of considering data characteristics when interpreting model outputs and their explanations.




These empirical findings strongly advocate for integrating forecastability analysis directly into the explainability workflow. Quantitative forecastability metrics offer significant practical value by serving as an essential filter or confidence score when interpreting explanation results (Kang et al., 2017; Petropoulos et al., 2022). By assessing metrics against predefined benchmarks (e.g., derived from noise), we can identify series where inherent data characteristics likely undermine model reliability. Low forecastability signals potential issues: the underlying forecast being explained may be inaccurate, the surrogate model might struggle to achieve high fidelity, and the feature relationships captured by the explanation could be unstable or noise-driven. Consequently, explanations associated with low-forecastability scores warrant lower confidence and can be appropriately flagged or filtered in practical applications. Explicitly acknowledging inherent data limitations via forecastability analysis thus provides a crucial layer of understanding. This helps manage user expectations regarding prediction certainty and prevents over-reliance on model outputs or their explanations when the underlying data simply does not support high confidence (Molnar, 2022). Ultimately, this combined framework of explainability and forecastability enables a more nuanced, trustworthy, and responsible interpretation of advanced forecasting systems.










5 Conclusion



This paper addressed the critical challenge of explaining complex ensemble time series forecasting models, specifically those generated by AutoML systems like AutoGluon, where direct explanation methods often prove unstable or infeasible. We proposed and validated a surrogate-based methodology, training a LightGBM model to mimic AutoGluon’s point forecasts with high fidelity. We generated stable local feature attributions, whose faithfulness was confirmed via a rigorous feature injection experiment. We also demonstrated the crucial role of per-item normalization in enabling meaningful interpretations across heterogeneous time series. This work highlighted the significant benefit achieved by integrating these surrogate-based explanations with forecastability analysis (e.g., using spectral predictability). This combination allows users to calibrate their trust in an explanation based on the inherent predictability, which we found directly correlates with both improved forecast accuracy and higher surrogate model fidelity, or lack thereof, in the underlying time series. This synergy bridges the gap between understanding model behavior and acknowledging data limitations, preventing over-reliance on potentially misleading explanations when data characteristics inherently limit predictive certainty. Such integrated approaches, balancing model interpretability with an understanding of data forecastability, are vital for the transparent and responsible deployment of advanced forecasting systems.








Appendix A Predictability Analysis Results




Table 1: M5 Dataset Predictability Analysis by Hierarchical Level




Level	
# Time Series	
# Forecastable Series	
Forecastable (%)	




Store	
10	
10	
100.0%	


Department	
7	
7	
100.0%	


Store-Department	
70	
66	
94.3%	


Product	
3049	
496	
16.3%	





Note: A time series was deemed ‘forecastable’ if its mean spectral predictability score was higher than its baseline score. The implementation of the spectral predictability analysis is detailed in the main text.







Appendix B Per-Item Normalization Illustration



Table 2: Example Items with Different Demand Scales



Item ID	
Mean Weekly Demand	
Std Dev Weekly Demand	




Item 0 (High Vol)	
1179.86	
315.96	


Item 1 (Med Vol)	
116.80	
26.83	


Item 2 (Low Vol)	
11.66	
2.84	




 Refer to caption 
Figure 4: Conceptual Illustration of SHAP Values With and Without Per-Item Normalization for Items of Different Scales.




Appendix C Correlation Between Spectral Predictability and Fidelity



This section places the correlation plot regarding Spectral Predictability and fidelity. The plot has been referenced in the main body of the paper.



 Refer to caption 
Figure 5: Surrogate Model Fidelity vs. Average Spectral Predictability. Left: using  R^{2}  metric. Right: using MAPE metric.




Appendix D Example of High vs Low Forecastability



This section provides the SHAP Explanations of two department-stores’ forecasting as the illustrution. The HOUSEHOLD_1 of CA_3 store is highly forecastable (high spectral predictibility), while HOBBIES_2 at TX_1 store has low spectral predictibility.




First, consider HOUSEHOLD_1 at CA_3, identified as a series with relatively high forecastability, as shown in Figure 6 in the Appendix. Figure 7 in the Appendix displays the forecast results. The plot clearly shows strong, regular patterns in the actual demand (green line). This plot indicates high forecast accuracy for both the AutoGluon-TS ensemble in this high-forecastability scenario. Furthermore, the surroga
  - rev_ev_6c182e9cbe6dc3d8d4b943f4 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [0, 8000): 
Conformal Expert Pools: Training-Free Probabilistic

Time-Series Forecasting Beyond Seasonality



Valery Manokhin

Email: Valery.Manokhin.2015@live.rhul.ac.uk

Affiliation: Independent researcher



Abstract

    
Conformal Seasonal Pools (CSP; Manokhin, 2026) showed that a forecaster with no
training at all, built only from past values at the same point in the season and from past
forecast errors, significantly outperformed DeepNPTS (Rangapuram et al., 2023), Amazon’s
learned non-parametric forecaster. CSP was the more accurate of the two on  66\%  of  232 
datasets, its  95\%  prediction intervals contained the outcome  90.1\%  of the time against
 57.8\%  for DeepNPTS, and DeepNPTS was  819  times slower. CSP was always meant to be the
simplest possible probabilistic forecasting baseline, a few lines of numpy code, and was never
designed as a full-fledged forecasting model. It forecasts the level of a series in one way only,
with the seasonal-naive forecast, and so leaves room for improvement on trending series, short
histories, changing volatility and series with many zeros.

    
We propose Conformal Expert Pools (CEP), a training-free successor. CEP replaces the single
seasonal-naive forecast by a pool of simple forecasters, builds its predictive distribution from
their past forecast errors, and adapts both the pool and the errors to the series being forecast.
No model is trained and no parameter is learned across series.

    
We evaluate CEP on the CSP benchmark of  232  datasets and  24{,}502  forecast windows, using
 95\%  prediction intervals. We report two main probabilistic scores, for both of which lower is
better: CRPS (Gneiting and Raftery, 2007), which measures the accuracy of the whole predictive
distribution, and the scaled interval score (MSIS; Makridakis et al., 2020), which penalises
intervals that are wide or that miss the outcome. Compared with CSP, CEP is better on  78\%  of
datasets by CRPS, on  84\%  by MSIS and on  83\%  by the unscaled Winkler score
(Winkler, 1972), and on  78\%  by the mean quantile loss used in the GluonTS and
DeepNPTS evaluations (Alexandrov et al., 2020; Rangapuram et al., 2023). On a typical dataset its CRPS is  14\%  lower and its
MSIS  23\%  lower (both  p<10^{-22} , paired Wilcoxon test; Wilcoxon, 1945), and
interval coverage rises from  90.1\%  to  92.2\% . CEP also has a lower CRPS than DeepNPTS on
 88\%  of datasets, than NPTS on  89\%  and than SeasonalNPTS on  83\% 
(Alexandrov et al., 2020). The improvement over CSP persists on the datasets from
families outside the development set (better on  76\%  by CRPS,  83\%  by MSIS and  81\%  by Winkler score) and on  36 
additional files from fev-bench (Shchur et al., 2025) outside the benchmark ( 78\% ,  81\% 
and  81\% ). Point forecasts improve as well: median MASE (Hyndman and Koehler, 2006) falls from  1.10  to
 1.01  and median RMSSE (Makridakis et al., 2022) from  0.94  to  0.87 .

    
Finally, we compare CEP with Laplace (Cotton, 2026c), an online ensemble forecaster that
borrowed from CSP: by its author’s account (Cotton, 2026a), after losing to CSP on
hourly data it adopted a “seasonal anchor”, which blends a recency-weighted average of past
values at the same point in the season, the idea behind CSP’s seasonal pool, with the
seasonal-naive value on which CSP centres its residuals. Its author states that “Laplace beats (almost) everything” (Cotton, 2026c) and
reports that it “beats” CSP on most series in three of four test collections
(Cotton, 2026b). Those claims rest on a narrow test: one-step-ahead
forecasts only, on a limited and unrepresentative set of series chosen by Laplace’s author (economic
series from one source and one hourly collection), with no interval widths or interval scores
reported. We tested them on the CSP benchmark, on  2{,}534  multi-step windows from  228  datasets
with the same history given to every method, and they do not hold on large-scale studies such as
this one. The first claim is false: plain CSP outperforms Laplace on  60\%  of datasets by CRPS and on  64\%  by interval
score, and its point forecasts are more accurate on  56\%  by MASE. Scored
alongside all the methods of the benchmark on these datasets, Laplace ranks sixth of seven on both
CRPS and interval score: below SeasonalNPTS on both, below DeepNPTS on CRPS, and with by far the
widest intervals of all seven ( 69\%  wider than CEP’s). Laplace’s author did not report
interval widths, although it is generally accepted that a probabilistic forecast is judged on
sharpness (interval width) together with calibration (coverage)
(Gneiting et al., 2007; Gneiting and Katzfuss, 2014); Laplace’s intervals are  44\%  wider
than CSP’s.
Its weakness is at multi-step horizons:
from  13  to  96  steps CSP has the lower CRPS on  65\%  of datasets. Its point forecast is
biased low (bias  -0.24  in scaled units, against  -0.02  for CEP and CSP) and on  54\%  of datasets
is less accurate than the seasonal-naive forecast. Absence of bias is a key requirement of any
forecaster: a forecast that is systematically too low means stock-outs in demand planning and
under-procurement for an energy supplier bidding into the grid. Laplace fails this requirement. It also
produces pathological forecasts: on electricity load it abandons the daily cycle and forecasts
negative demand within a day, in  7.6\%  of forecasts of non-negative series its median goes below
zero, and on some series its forecast distribution becomes numerically unstable, with intervals
fifteen orders of magnitude wider than the data and CRPS more than ten times CSP’s on  9  datasets. From a cold start Laplace takes about  7{,}700  times longer than CSP, from  2{,}500  times at
horizons up to  12  to  24{,}000  times beyond  96 , where a single forecast takes  107  seconds, and
the longest horizons cannot be run in practice. CEP in turn is better than Laplace on
 82\%  of datasets by CRPS, on  80\%  by MSIS and on  82\%  by Winkler score, its intervals are about  40\%  narrower, and it
runs  271  times faster.

  

††year: 2026††workshop: Preprint††proceedings: Preprint: November 2026
keywords

conformal prediction; probabilistic forecasting; time series; training-free baselines; forecast
combination; calibration; forecast accuracy; forecast evaluation; prediction intervals; CRPS;
interval score; Winkler score; MSIS; quantile loss; MASE; RMSSE; coverage




1 Introduction



A probabilistic forecast gives a range of plausible future values, not a single number. The usual
way to produce one is to train a model. Manokhin (2026) showed that training is not
always needed. Conformal Seasonal Pools (CSP) produces future scenarios in two simple ways: it
draws past values from the same point in the seasonal cycle (the same hour of the day, say), and
it adds past errors of the seasonal-naive forecast (“the same as one season ago”) to that
forecast. Prediction intervals are read directly from the scenarios. With no training and no
learned parameters, CSP was compared with DeepNPTS (Rangapuram et al., 2023), a learned
non-parametric forecaster from Amazon, on  232  datasets. That comparison found three things.


• 

Accuracy. CSP had the lower CRPS on  66\%  of the datasets.




• 

Coverage. DeepNPTS’s  95\%  intervals contained the outcome only  57.8\%  of the time,
against  90.1\%  for CSP, and on many forecasts its coverage collapsed altogether: in  20.4\%  of
forecast windows the DeepNPTS interval contained the outcome at none of the forecast steps, against
 1.5\%  for CSP. On the six datasets on which DeepNPTS was originally introduced, the worst tenth
of its windows had coverage of  0.04  or less.




• 

Cost. DeepNPTS was  819  times slower:  5.52  seconds per forecast against  6.75 
milliseconds, and  37.6  hours of processor time to train  1{,}205  networks, where CSP trains
nothing.





The paper argued that CSP should be a mandatory baseline.




CSP was designed from the start to be the simplest possible
  - rev_ev_b96bf2bb680f44fd68683ea5 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [8000, 16000):  probabilistic forecasting baseline,
one that can be implemented in a few lines of numpy code. It was never intended as a full-fledged
forecasting model, and that simplicity sets its scope. Its only forecast of
where the series is heading is the seasonal-naive forecast. When a series trends, when the history is too short to contain
many values from the same point in the cycle, when volatility changes, or when most observations
are zero, errors of the seasonal-naive forecast are a less reliable guide to the future. In the
CSP benchmark this shows up as intervals that contain the outcome only  56\%  of the time on histories
of  30  points or fewer, and  82\%  of the time at horizons up to  12  steps, against a target of
 95\% . Both groups are dominated by yearly, quarterly and monthly series.




This paper asks how far the training-free idea can be pushed without giving up what made CSP
useful: no fitting across series, a few lines of dependencies, and cost low enough to run as a
default. Our answer, Conformal Expert Pools (CEP), replaces the single seasonal-naive forecast by a
pool of simple forecasters and builds the predictive distribution from their past errors, adapted
to the series being forecast.




Contributions.




1. 

A training-free probabilistic forecaster, CEP, that extends CSP beyond the
seasonal-naive forecast (Section 3).




2. 

An evaluation on  232  datasets with dataset-level inference, a held-out split by dataset
family, and a further test set of  36  files from outside the corpus
(Sections 4–5).




3. 

A like-for-like comparison with the Laplace forecaster of Cotton (2026c) on
 2{,}534  windows from  228  datasets, which shows that published claims of Laplace’s superiority over CSP do not hold on large-scale
studies such as the CSP benchmark (CSP wins on  60\%  of datasets by CRPS and  64\%  by interval score, with Laplace about
 7{,}700  times slower), and in which CEP clearly outperforms Laplace: it has the lower
CRPS on  82\%  of datasets, the lower interval score on  80\%  (MSIS) and  82\%  (Winkler) and the more accurate point forecast
(MASE) on  71\% , while Laplace is more than two orders of magnitude slower ( 271  times;
Sections 5.4–5.6). The comparison also shows that Laplace exhibits
pathological behaviour: it forecasts negative values for non-negative series, loses the seasonal
cycle at multi-step horizons and becomes numerically unstable on some series. Its cost rules out
standard large-scale evaluations: at its measured speed Laplace would need about  52 
processor-hours to forecast the  100{,}000  series of the M4 competition and about  105 
processor-hours for the  42{,}840  series of the M5 competition, against  66  and  130  seconds
for CSP.










How to read the results.



We score forecasts with CRPS and with the scaled interval
score (MSIS); for both, lower is better, and Section 4 defines them. A method
“wins” a dataset when its average score on that dataset is the lower one. Coverage is the share
of outcomes that fall inside the  95\%  prediction interval, so the target is  0.95 .




We use “conformal” in the sense of the CSP paper: predictive distributions are built from
empirical pools of past non-conformity scores (signed forecast residuals). As in the CSP paper (Manokhin, 2026), we make no formal coverage claim for CEP. Split-conformal constructions have been shown to remain approximately valid
under temporal dependence (Oliveira et al., 2024; Barber and Pananjady, 2025), and we
establish coverage empirically, in large-scale tests: at a nominal level of  95\%  CEP’s intervals
contained the outcome  92.2\%  of the time over  24{,}502  forecast windows from  232  datasets.








2 Related Work



Training-free samplers.



NPTS and its seasonal variant sample from past values with a
recency or phase kernel (Alexandrov et al., 2020); DeepNPTS learns the kernel
(Rangapuram et al., 2023). CSP (Manokhin, 2026) adds signed residual draws around the
seasonal-naive forecast. CEP belongs to this family of training-free samplers.






Conformal prediction for time series.



Split conformal prediction
(Vovk et al., 2005; Papadopoulos et al., 2002; Lei et al., 2018) calibrates on held-out
residuals; Barber and Pananjady (2025) and Oliveira et al. (2024) show that its
coverage loss under temporal dependence is bounded for mixing processes, which supports
calibrating on residuals from the same series. Weighted variants down-weight old scores
(Barber et al., 2022). Online methods adjust a threshold after each outcome: adaptive conformal
inference (Gibbs and Candès, 2021), its aggregated form (Zaffran et al., 2022), conformal PID
control (Angelopoulos et al., 2023) and decaying step sizes (Angelopoulos et al., 2024).
Multi-step versions must handle delayed feedback and dependence across horizons
(Stankevičiūtė et al., 2021; Hallberg Szabadváry, 2024; Wang and Hyndman, 2024). Ensemble approaches aggregate
conformal sets or calibrators with online weights (Xu and Xie, 2021; Gasparin and Ramdas, 2024; Liu et al., 2026).
CEP draws on this literature. It
differs in being a batch procedure that returns a full sample-based predictive distribution rather
than an interval wrapped around an external forecaster.








3 Method



This section describes CEP at the level of its design principles.




Input and output.



CEP takes the history of a single series, its seasonal period, a
forecast horizon and a nominal level. It returns a set of future scenarios (samples) and a
prediction interval for every step of the horizon. It uses no covariates and no other series.






From one forecaster to a pool.



CSP places past errors around one forecast of the
level of the series, the seasonal-naive forecast. CEP replaces that single forecast by a pool of
simple, classical point forecasters (“experts”). All of them have fixed settings. Nothing is fitted to the series and nothing is
learned across series.






Empirical error pools.



As in CSP, uncertainty is not modelled parametrically. The
predictive distribution is built from the errors the experts actually made on the history of the
same series, so the forecast inherits the empirical shape of those errors.






Adaptation.



CEP adapts to the series being forecast, using the history of that series
alone.






Training-free.



CEP has no training stage, no learned parameters and no
hyper-parameter search. The median time per
forecast on the corpus is  39  ms on one core (Section 5.6).






What Laplace took from CSP.



CEP shares no code with Laplace.
Laplace took its seasonal anchor from its comparison with CSP. In July 2026 the Laplace of the time lost to CSP’s default configuration on
 91\%  of the M4-Hourly series by CRPS (Cotton, 2026b). Its author traced the gap to
the seasonal location and added a seasonal_anchor component to Laplace’s default
candidates: an equal blend of a recency-weighted mean of past values at the same seasonal phase and
the value one season ago. The first is the quantity CSP’s seasonal pool samples from; the second is
the seasonal-naive forecast around which CSP places its residuals. The change improved Laplace’s
median CRPS on M4-Hourly by  8.3\% , and the author’s page on CSP states that Laplace “adopted a
seasonal anchor as a result” of that comparison (Cotton, 2026a). CSP is not credited
correctly for this: neither the package’s README nor the documentation of the component in the code
names CSP as its source.








4 Experimental Design



Benchmark and protocol.



We reuse the CSP benchmark (the “corpus”) without change
(Manokhin, 2026):  232  datasets and  24{,}502  forecast windows. A window is one
forecast: a series is cut at an origin, the method sees everything before the cut, and its
forecast is scored against the next  H  observations. Every method produces  N=200  samples and a
 95\%  prediction interval ( \alpha=0.05 ), with fixed random seeds. Results for CSP, CSP-Nixtla
(Nixtla, 2026), DeepNPTS (Rangapuram et
  - rev_ev_af345aa264a9ff1eb3e51cb6 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [16000, 24000):  al., 2023), NPTS, SeasonalNPTS
(Alexandrov et al., 2020) are the stored results of that paper; CEP is
scored on the same windows by the same code.






Probabilistic metrics.



All scores are lower-is-better except coverage.


• 

CRPS (Gneiting and Raftery, 2007) measures the accuracy of the whole predictive
distribution; for a point forecast it reduces to the absolute error. We divide it by the average
error of the seasonal-naive forecast on the history, so that values are comparable across series;
a value of  1  means “as accurate as seasonal naive was in the past”.




• 

MSIS (Makridakis et al., 2020) is the Winkler interval score
(Winkler, 1972) with the same scaling. It is the width of the interval plus a penalty
each time the outcome falls outside, so it rewards intervals that are narrow and still contain the
outcome.




• 

Winkler score is the same interval score without the scaling, in the units of the
data. Because it is not comparable across series of different size, we use it only to count wins
within a dataset, as a check that conclusions do not depend on the scaling.




• 

Quantile loss (normalised mean quantile loss, MQL) is the metric of the GluonTS
library and of the DeepNPTS paper (Alexandrov et al., 2020; Rangapuram et al., 2023), and was
reported in the CSP paper. It is the pinball loss (Koenker and Bassett, 1978) of the forecast
quantiles at levels  0.1,0.2,\dots,0.9 , summed over the horizon, doubled, divided by the sum of
absolute outcomes and averaged over the nine levels. We use the same nine levels and the same
scaling as the CSP paper. Because the levels stop at  0.1  and  0.9  it does not see the tails of
the distribution, so we report it as a secondary score.




• 

Coverage is the share of outcomes inside the  95\%  interval; the target is  0.95 .




• 

Width is the average interval width, scaled like MSIS.










How methods are compared.



The unit of comparison is the dataset, not the window,
because windows from one dataset are not independent. Scores are first averaged within each
dataset. A method wins a dataset when its average is lower. The ratio between two
methods is the geometric mean of their per-dataset score ratios: a ratio of  0.86  means the first
method’s score is  14\%  lower on a typical dataset. Ratios come with a  95\%  bootstrap interval
( 4{,}000  resamples of datasets), and differences are tested with the paired Wilcoxon signed-rank
test (Wilcoxon, 1945). Mean ranks order the methods on each dataset ( 1  is
best) and average the positions.






Development and held-out data.



The corpus was assembled in stages (“tiers”). Design
comparisons were run on the datasets of the first two tiers, the development set. The
remaining datasets are divided in two. Related families share a source with
a development dataset, for example another frequency of the M4 competition. Unseen families
do not.






Fresh data.



As a further check outside the corpus we downloaded  36  files from  23 
dataset families of fev-bench (Shchur et al., 2025): electricity load and prices, cloud
workloads, retail, epidemiology and macroeconomic panels. We built  1{,}341  windows from them,
with up to  20  series per file and up to ten origins per series (three for most). We call this the fresh data. DeepNPTS and NPTS were not run on these.






Point-forecast metrics.



A single-number forecast is taken from the samples: the
median for absolute-error metrics and the mean for squared-error metrics. All are lower-is-better.
MASE (Hyndman and Koehler, 2006) is the mean absolute error divided by the past error of the
seasonal-naive forecast. RMSSE (Makridakis et al., 2022) is its squared-error counterpart.
WAPE is total absolute error divided by total absolute actuals. Relative MAE is the
mean absolute error divided by that of a seasonal-naive forecast over the same horizon, so values
below  1  beat seasonal naive. Bias is the mean signed error in MASE units; negative means
the forecasts are too low.








5 Results



Summary.



CEP is the best of the six methods on the corpus on both probabilistic
scores (Section 5.1). Its advantage over CSP is of similar size on datasets outside
the development set (Section 5.2) and on the fresh data (Section 5.3). It
is better than Laplace on four datasets in five at a small fraction of the cost
(Sections 5.4 and 5.6), and its point forecasts are more accurate than
those of CSP and Laplace (Section 5.5).






5.1 The full corpus



Table  gives the scores of the six methods, with every dataset counting equally.
CEP has the best mean rank on CRPS ( 1.81 ) and on MSIS ( 1.77 ), and the lowest median CRPS and
MSIS. Its intervals are narrower than CSP’s (median width  5.59  against  6.40 ) and still contain
the outcome more often (coverage  0.922  against  0.901 ).








Method	
CRPS rank	
MSIS rank	
CRPS	
MSIS	
MSIS (mean)	
Width	
Coverage	




CEP	
1.81	
1.77	
0.749	
7.98	
24.4	
5.59	
0.922	


CSP	
3.06	
3.22	
0.841	
10.23	
29.4	
6.40	
0.901	


CSP-Nixtla	
3.36	
3.51	
0.842	
10.17	
36.3	
6.10	
0.872	


SeasonalNPTS	
3.99	
4.06	
0.900	
11.38	
43.3	
4.79	
0.763	


DeepNPTS	
4.08	
4.91	
0.960	
18.40	
48.1	
2.76	
0.578	


NPTS	
4.71	
3.53	
1.284	
10.58	
41.5	
7.74	
0.857	











CEP vs	
CRPS wins	
CRPS ratio (95% CI)	
MSIS wins	
MSIS ratio (95% CI)	
Winkler wins	
 p  (CRPS)	
 p  (MSIS)	




CSP	
78%	
0.86 (0.83, 0.88)	
84%	
0.77 (0.74, 0.80)	
83%	
 <10^{-22} 	
 <10^{-24} 	


CSP-Nixtla	
81%	
0.84 (0.80, 0.87)	
87%	
0.71 (0.67, 0.75)	
86%	
 <10^{-24} 	
 <10^{-29} 	


DeepNPTS	
88%	
0.76 (0.72, 0.80)	
95%	
0.46 (0.42, 0.50)	
92%	
 <10^{-29} 	
 <10^{-37} 	


SeasonalNPTS	
83%	
0.67 (0.60, 0.73)	
81%	
0.62 (0.57, 0.67)	
78%	
 <10^{-27} 	
 <10^{-26} 	


NPTS	
89%	
0.57 (0.52, 0.62)	
76%	
0.66 (0.60, 0.71)	
73%	
 <10^{-33} 	
 <10^{-22} 	







Table  compares CEP with each baseline in turn. Against CSP, CEP has the lower
CRPS on  182  of  232  datasets ( 78\% ), the lower MSIS on  194  ( 84\% ) and the lower unscaled
Winkler score on  193  ( 83\% ). On a typical
dataset its CRPS is  14\%  lower and its MSIS  23\%  lower (ratios  0.86  and  0.77 ). Counting
individual windows instead of datasets, CEP has the lower CRPS in  72\%  of windows and the lower
interval score in  74\% . Against DeepNPTS, CEP wins  204  datasets ( 88\% ) on CRPS,  220 
( 95\% ) on MSIS and  214  ( 92\% ) on the Winkler score. The narrowest margins in the table are
against NPTS on the interval scores:  177  datasets ( 76\% ) on MSIS and  169  ( 73\% ) on the
Winkler score. Scaled and unscaled interval scores give the same picture throughout.




Quantile loss.



Table  repeats the comparison on the quantile loss. CEP
has the lower quantile loss than CSP on  181  of  232  datasets ( 78\% ), with a loss  13\%  lower
on a typical dataset (ratio  0.87 ), and than DeepNPTS on  189  ( 81\% ). It wins at least  77\% 
of datasets against every baseline. The quantile loss therefore agrees with CRPS: against CSP the
two scores give  78\%  of datasets each.







Comparison	
Wins	
Ratio (95% CI)	
Median	
 p 	


Corpus: CEP against	




CSP	
78%	
0.87 (0.84, 0.89)	
0.194	
 <10^{-18} 	


CSP-Nixtla	
77%	
0.88 (0.85, 0.90)	
0.193	
 <10^{-16} 	


DeepNPTS	
81%	
0.87 (0.83, 0.91)	
0.209	
 <10^{-12} 	


SeasonalNPTS	
80%	
0.72 (0.67, 0.77)	
0.267	
 <10^{-21} 	


NPTS	
84%	
0.64 (0.60, 0.69)	
0.297	
 <10^{-23} 	





Complete misses are rarer with CEP. The share of windows in which the interval contains none of
the  H  outcomes is  0.4\%  for CEP,  1.5\%  for CSP and  20.4\%  for DeepNPTS. Coverage is below
 0.85  on  28  datasets for CEP and on  34  for CSP. Figure  shows the
distribution of coverage across datasets: CEP removes most of CSP’s poorly covered datasets, and
the two methods are similar above  0.85 . Figure (a) shows the per-dataset score
ratios: most datasets lie below  1 , where CEP is better.






How to read Figure .



For each dataset we divide CEP’s score by the
other method’s score. A ratio of  1
  - rev_ev_44cd37e01a30338413fa8052 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [24000, 32000):   is a tie; a ratio below  1  means CEP is the more accurate of
the two on that dataset, and a ratio of  0.5  means its error is half as large; a ratio above  1 
means the other method is more accurate. The datasets are then sorted from the one most favourable
to CEP to the one least favourable and drawn from left to right, so each curve can only rise. Two
things can be read from a curve. The point at which it crosses the horizontal line at  1  is the
share of datasets on which CEP wins. How far the curve lies below the line shows how large those
wins are. The solid curve is CRPS and the dashed curve is MSIS. In panel (a), against CSP, the
curves stay below  1  for  78\%  of datasets on CRPS and  84\%  on MSIS, mostly a little below:
CEP wins often and by moderate margins. Panel (b), against Laplace, is discussed in
Section 5.4.












5.2 Held-out families



A method can look good on the data it was developed on and worse elsewhere. Table 
therefore splits the corpus into the development set, related families and unseen families. On the
unseen-family datasets CEP beats CSP on  76\%  by CRPS, on  83\%  by MSIS, on  81\%  by Winkler
score and on  76\%  by quantile loss. Its CRPS is  15\%  lower and its MSIS  22\%  lower on a typical dataset (ratios  0.85  and
 0.78 , both  p<10^{-13} ). The related families give similar ratios ( 0.89  and  0.79 ). The
development set gives larger gains ( 0.80  and  0.66 ). The coverage gain is concentrated where CSP was weak: on unseen families CSP already
covers  0.915  and CEP reaches  0.922 .








Split	
Coverage	
CRPS wins	
CRPS ratio (95% CI)	
MSIS wins	
MSIS ratio (95% CI)	
Winkler wins	




	
CEP	
CSP	
	
	
	
	
	


Development	
0.941	
0.871	
86%	
0.80 (0.73, 0.88)	
86%	
0.66 (0.55, 0.78)	
86%	


Related families	
0.917	
0.874	
83%	
0.89 (0.86, 0.92)	
83%	
0.79 (0.73, 0.85)	
86%	


Unseen families	
0.922	
0.915	
76%	
0.85 (0.81, 0.89)	
83%	
0.78 (0.74, 0.82)	
81%	









5.3 Fresh data



On the  36  fresh files (Table ) CEP has the lower CRPS on  28  ( 78\% ) and the
lower MSIS on  29  ( 81\% ), with  p=0.002  and  p<10^{-4} ; it also has the lower Winkler score
on  29  and the lower quantile loss on  26  ( 72\% ,  p=0.006 ). On a typical file its CRPS is  16\% 
lower and its MSIS  25\%  lower (ratios  0.84 , interval  0.74 – 0.93 , and  0.75 , interval
 0.66 – 0.85 ). Coverage is  0.904  against  0.877 .








Method	
Coverage	
CRPS	
MSIS	
Width	
CRPS wins	
MSIS wins	
Winkler wins	
 p  (CRPS)	
 p  (MSIS)	




CSP	
0.877	
1.016	
15.52	
7.29	
–	
–	
–	
–	
–	


CEP	
0.904	
0.886	
13.27	
7.33	
78%	
81%	
81%	
 0.002 	
 <10^{-4} 	









5.4 Comparison with Laplace



The published claims and what they rest on.



The author of Laplace states that
“Laplace beats (almost) everything” and that it gives ground to CSP only “narrowly”, on strongly
seasonal data, attributing that loss to CSP being given the seasonal period
(Cotton, 2026c). The supporting comparison reports Laplace “beating” CSP on  82  to  99\%  of
series in three collections and losing on the fourth (Cotton, 2026b).
Table  sets that comparison beside ours. It is narrow in three ways.


• 

One step ahead only. Every forecast is for the next observation. Multi-step
forecasting, the usual practical task, is not tested.




• 

A limited and unrepresentative choice of data. Three of the four collections are
economic change series from a single source (FRED); the fourth is M4-Hourly. The series were chosen
by Laplace’s author. A handful of collections picked by the author of the method under test, almost all of them from
one source, is not an acceptable basis for a claim of general superiority. It falls well short of
professional benchmarking practice and of the current standard in forecasting, which is
large-scale evaluation on many datasets from many domains and frequencies, fixed in advance and
independent of the method being promoted: the M competitions
(Makridakis et al., 2020; Makridakis et al., 2022), the Monash archive (Godahewa et al., 2021),
GIFT-Eval (Aksu et al., 2024), TFB (Qiu et al., 2024), ProbTS (Zhang et al., 2024) and
fev-bench, the benchmark maintained by Amazon (Shchur et al., 2025). Professional
practice, as those benchmarks embody it, has four requirements, and the comparison meets none of
them. The data are assembled by someone other than the author of the method being tested, and
before it is tested. They cover many domains, frequencies and series lengths, so that no single
kind of series decides the result. Forecasts are made at the horizons at which forecasts are
actually used, not one step ahead only. And every standard measure is reported, including those on
which the method does badly. A comparison that fails all four is a demonstration prepared by the
method’s author, not a benchmark.




• 

Two metrics. Only CRPS and log-likelihood are reported. Interval width, interval score
and, for CSP, coverage are not reported. This departs from accepted practice: probabilistic
forecasts are evaluated by maximising sharpness, that is the narrowness of the predictive
intervals, subject to calibration, so width and coverage are reported together
(Gneiting et al., 2007; Gneiting and Raftery, 2007; Gneiting and Katzfuss, 2014). On our data these are unfavourable to Laplace: its
intervals are  44\%  wider than CSP’s (median scaled width  9.40  against  6.54 ).





A result obtained this way does not support a claim of general superiority. Stated directly: the
claim that Laplace “beats (almost) everything” is false, and the evidence offered for it is
cherry-picked twice over, in the data and in the metrics. The data are a handful of collections
chosen by the method’s own author, almost all from one source. The metrics are CRPS and
log-likelihood only. CRPS is an accepted proper scoring rule (Gneiting and Raftery, 2007). The
log-likelihood is also a proper score, but it is not what forecasting is benchmarked on: none of
the benchmarks cited above uses it, it can only be computed for methods that output a density, so
that sample-based forecasters such as CSP must first be smoothed into one, and it is dominated by
the density assigned to a few extreme outcomes. What the comparison leaves out is what the field
has agreed on for decades. Calibration and sharpness, that is the coverage and the width of
prediction intervals, are the accepted pair of criteria for a probabilistic forecast
(Gneiting et al., 2007; Gneiting and Katzfuss, 2014); interval widths are not reported. The
Winkler interval score, which combines the two in a single number, has been in use since
Winkler (1972) and is the interval metric of the M4 competition
(Makridakis et al., 2020); it is not reported either. A study that selects its own data, omits
interval width and omits the standard interval score cannot establish that one forecaster is
better than another, and on these omitted measures Laplace is the worse of the two.







	


Comparison published by Laplace’s author
	


This paper
	






Forecast horizon
	


One step ahead only
	


Multi-step,  1  to  168  steps
	




Data
	


 1{,}409  series in four collections: daily, weekly and monthly FRED economic change series, and M4-Hourly
	


 228  datasets: energy, transport, retail, web traffic, finance, economics, health, weather, cloud workloads, M-competitions
	




Choice of data
	


By Laplace’s author
	


The CSP corpus, fixed beforehand
	




Probabilistic metrics
	


CRPS and log-likelihood
	


CRPS, MSIS, Winkler score, coverage, interval width
	




Interval width, interval score
	


Not reported
	


Reported
	




Point accuracy
	


Not reported
	


MASE, RMSSE, bias
	




Runtime
	


Not reported for this comparison
	


Reported
	




History
	


Each method’s own
	


Identical for all methods
	




Result
	


Laplace “wins”  82 – 99\%  of FRED series by CRPS and loses M4-Hourly
	


CSP wins  60\%  of datasets by CRPS and  64\%  by interval score
	







The claims tested on the CSP benchmark.




  - rev_ev_5d50417e0993c38e872371c1 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [32000, 40000): We ran Laplace on the CSP benchmark, with
multi-step horizons and identical history for every method:  2{,}534  windows from  228  of its
datasets, which we call the Laplace subset. The claims of Laplace’s author do not hold on large-scale
studies such as this one. Plain CSP has the lower CRPS than Laplace on  137  of  228  datasets
( 60\% ) and the lower interval score on  147  ( 64\% ), by both MSIS and the Winkler score
( p<10^{-5}  and  p<10^{-4} ). Its point forecasts are also more accurate: CSP has the lower MASE
on  128  datasets ( 56\% ) and the lower RMSSE on  120  ( 53\% ). CSP’s advantage is at
multi-step horizons, which a one-step test cannot see.






Cost.



Every forecast is timed from a cold start: for Laplace this includes reading its
warm-up observations. CSP needs  1.9  seconds for the  2{,}534  forecasts and Laplace  14{,}664 
seconds, about  7{,}700  times longer. The gap widens with the horizon. Per forecast, Laplace is
about  2{,}500  times slower than CSP at horizons up to  12  and about  24{,}000  times slower
beyond  96 , where one forecast takes  107  seconds
(Table ). Its cost per observation grows roughly with the square of the horizon. At
the longest horizons Laplace is impractical to run: this is why only  2{,}534  of the benchmark’s
 24{,}502  windows could be included and why the dataset with
 H=336  was left out, where by our cost fit a single forecast would take about six minutes. The
same holds for the standard forecasting competitions. Timed on samples of their series, Laplace
would need about  52  processor-hours for the  100{,}000  series of M4 (Makridakis et al., 2020)
and about  105  processor-hours for the  42{,}840  series of the M5 uncertainty track
(Makridakis et al., 2022), at  8.8  seconds per M5 series; CSP forecasts all of M4 in  66  seconds
and all of M5 in  130  seconds.






CEP against Laplace.



Table  compares Laplace, CSP and CEP when all three are given the same
history. CEP has the lower CRPS on  187  of  228  datasets ( 82\% ), the lower MSIS on  183 
( 80\% ) and the lower Winkler score on  186  ( 82\% ). On a typical dataset its CRPS is  43\%  lower than Laplace’s and its MSIS  48\%  lower
(ratios  0.57  and  0.52 ). Its intervals are  41\%  narrower at the median ( 5.57  against
 9.40 ).








Method	
CRPS	
MSIS	
Width	
CRPS wins	
MSIS wins	
Winkler wins	
 p  (CRPS)	
 p  (MSIS)	




CEP	
0.756	
7.52	
5.57	
82%	
80%	
82%	
 <10^{-20} 	
 <10^{-15} 	


CSP	
0.824	
10.12	
6.54	
60%	
64%	
64%	
 <10^{-5} 	
 <10^{-4} 	


Laplace	
0.960	
11.68	
9.40	
–	
–	
–	
–	
–	









Laplace among all methods.



Table  reports Laplace in the same way
as the other methods of the benchmark: all seven methods are scored on the  228  datasets on which
Laplace was run, with ranks computed among the seven. The result is stark. Laplace is near the
bottom of the table: it ranks sixth of seven on CRPS and sixth of seven on MSIS. On CRPS it ranks
below every method except plain NPTS, including SeasonalNPTS, a kernel sampler with no model at
all, and DeepNPTS, the method that CSP had already beaten. On MSIS it ranks below every method
except DeepNPTS, and so below both NPTS and SeasonalNPTS. CEP, CSP and CSP-Nixtla are each ahead of
it on both scores. Its intervals are also by far the widest of the seven methods: a median width
of  9.40 , against  7.15  for the next widest (NPTS),  6.54  for CSP and  5.57  for CEP, that is
 31\% ,  44\%  and  69\%  wider. Laplace buys its coverage with width and still loses on the
interval score. A
forecaster said to beat almost everything finishes behind elementary non-parametric samplers on a
benchmark of  228  datasets.








Method	
CRPS rank	
MSIS rank	
CRPS	
MSIS	
Width	
CRPS wins	
MSIS wins	




CEP	
2.23	
2.38	
0.756	
7.52	
5.57	
82%	
80%	


CSP-Nixtla	
3.75	
3.94	
0.819	
9.45	
5.93	
58%	
61%	


CSP	
3.81	
3.73	
0.824	
10.12	
6.54	
60%	
64%	


DeepNPTS	
4.36	
5.22	
0.973	
18.28	
2.50	
50%	
38%	


SeasonalNPTS	
4.45	
4.19	
0.920	
10.73	
4.61	
51%	
59%	


Laplace	
4.50	
4.67	
0.960	
11.68	
9.40	
–	
–	


NPTS	
4.91	
3.87	
1.200	
10.12	
7.15	
48%	
64%	







The picture varies by dataset (Figure b, read as explained in
Section 5.1). The curves stay below  1 , where CEP is the more accurate, for  82\% 
of datasets on CRPS and  80\%  on MSIS, and they lie much further below  1  than in panel (a): the
wins over Laplace are larger than the wins over CSP. The part of each curve above  1 , at the
right, is the minority of datasets on which Laplace is the more accurate. CEP’s CRPS is less than half of Laplace’s on  45 
datasets ( 20\% ) and less than a tenth of it on  9 . On these Laplace fails in one of two ways: on Bitcoin and CIF 2016 its forecast distribution becomes
numerically unstable and produces enormous values, and on electricity load (Australian, Taylor and
Zurich) and M4-Hourly it abandons the cycle and forecasts negative values. These cases push Laplace’s mean MSIS above  10^{14} , which is why
Table  reports medians.






Pathological forecasts.



Win rates do not show what a forecast looks like.
Figure  shows five of Laplace’s forecasts from the benchmark, with CSP’s
interval from the same history. On three electricity series (Australian half-hourly demand, ERCOT
West and the Taylor load series) Laplace’s forecast leaves the daily cycle. On the Australian and
Taylor series its median falls roughly linearly and becomes negative within a day; on ERCOT West
the lower end of its  95\%  interval is negative at  19  of the  24  steps. On
the Taylor series, where load lies between  21{,}000  and  37{,}000 , the lower end of its  95\% 
interval reaches  -109{,}000 . On an M4-Hourly series that lies between  294  and  800  its interval
runs from  -4{,}242  to  1{,}763 , and its median forecast has a mean absolute error of  874  against
 26  for CSP. On the Bitcoin hash rate, of order  10^{20} , its interval reaches  10^{35} . The four seasonal cases share one pattern: at
multi-step horizons Laplace does not carry the cycle forward but extends the last movement of the
series and widens the interval with the horizon, as a random walk would.




Two counts show that these are not isolated cases. First, in  2{,}460  of the  2{,}534  windows
every outcome is non-negative; Laplace’s median forecast goes below zero in  187  of them ( 7.6\% ),
against  12  for CSP and  2  for CEP. Second, Laplace’s point forecast is less accurate than the
seasonal-naive forecast over the same horizon on  122  of  227  datasets ( 54\% ), against  76 
( 33\% ) for CSP and  57  ( 25\% ) for CEP.






On the fresh data, again with the same history for all methods (Table ), CEP
has the lower CRPS on  29  of  36  files ( 81\% ), the lower MSIS on  25  ( 69\% ) and the lower
Winkler score on  26  ( 72\% ). The median
MSIS is  9.60  for CEP against  19.26  for Laplace.







Method	
CRPS	
MSIS	
Width	
CRPS wins	
MSIS wins	
Winkler wins	




CEP	
0.948	
9.60	
7.36	
81%	
69%	
72%	


CSP	
0.995	
10.54	
7.78	
61%	
53%	
53%	


Laplace	
1.046	
19.26	
12.58	
–	
–	
–	







Summary of the evidence on Laplace.



Every measure reported in this section points the
same way. Laplace is less accurate than CSP on most datasets by CRPS, by interval score and by
point error. Its intervals are the widest of all the methods compared. It ranks sixth of seven
methods. It produces forecasts that are impossible for the data, and it becomes numerically
unstable on some series. It costs thousands of times more to run than the baseline it loses to.
None of these findings depends on a single dataset or a single metric, and none of them is visible
in the comparison published by its author, because that comparison does not measure them.








5.5 Point-forecast accuracy



A probabilistic forecaster should also give a good single-number forecast.
Table  reports point metrics. On the full corpus, CEP lowers the median MASE from
 1.10  (CSP) to  1.01  and the median RMSSE from  0.94  to  0.87 . It wins  181  of  232  datasets
  - rev_ev_6805f4ffbca2e0ff19119792 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [40000, 48000): 
( 78\% ) on MASE and  177  ( 76\% ) on RMSSE, with errors about  11\%  and  12\%  lower on a
typical dataset (ratios  0.89  and  0.88 , both  p<10^{-13} ). Its absolute error is  25\%  below
that of a seasonal-naive forecast over the same horizons.




On the Laplace subset, CEP has the lower MASE on  162  of  228  datasets ( 71\% ) and the lower
RMSSE on  160  ( 70\% ). Laplace’s point forecast is on average worse than seasonal naive on these
windows (relative MAE  1.22 ) and tends to be too low (bias  -0.24 , against  -0.02  for CEP).
Absence of bias is a key requirement of any forecaster, because a bias does not average out: it is
the same error made again and again in the same direction. A forecast that is systematically too
low makes a retailer or manufacturer order and stock too little, which means stock-outs and lost
sales; it makes an energy supplier buy or bid too little for the grid, which means buying the
shortfall at imbalance prices; and no amount of interval width repairs it, because the whole
distribution is centred in the wrong place. Laplace fails this requirement: its bias is
 -0.24 , against  -0.02  for CSP and CEP on the same windows.








Test set	
Method	
MASE	
RMSSE	
WAPE	
rel. MAE	
Bias	
MASE wins	
RMSSE wins	


Corpus, full history ( n=232 )	
CEP	
1.012	
0.867	
0.170	
0.748	
-0.091	
78%	
76%	


	
CSP	
1.101	
0.945	
0.183	
0.875	
-0.060	
–	
–	


Corpus, Laplace subset ( n=228 )	
CEP	
1.021	
0.867	
0.150	
0.772	
-0.022	
71%	
70%	


	
CSP	
1.128	
0.960	
0.180	
0.870	
-0.018	
56%	
53%	


	
Laplace	
1.213	
1.052	
0.260	
1.222	
-0.238	
–	
–	


Fresh, full history ( n=36 )	
CEP	
1.194	
0.990	
0.167	
0.871	
-0.071	
75%	
69%	


	
CSP	
1.434	
1.188	
0.163	
0.984	
-0.093	
–	
–	


Fresh, Laplace subset ( n=36 )	
CEP	
1.187	
1.010	
0.140	
0.886	
-0.052	
78%	
81%	


	
CSP	
1.363	
1.121	
0.159	
0.987	
-0.209	
56%	
56%	


	
Laplace	
1.469	
1.173	
0.248	
1.581	
-0.508	
–	
–	









5.6 Runtime



On the full corpus CEP needs  1{,}778  seconds of computing time on one processor core for all
 24{,}502  forecasts, a median of  39  milliseconds per forecast; CSP needs  40  seconds in total.
Table  gives the median time per forecast on the Laplace subset, with all three
methods timed in the same run. For Laplace the time is that of reading the warm-up observations
one by one and then producing the forecast. Depending on the horizon, CEP is between  77  and
about  1{,}300  times faster than Laplace, and roughly  20  to  30  times slower than CSP.








Horizon  H 	
CSP (ms)	
CEP (ms)	
Laplace (ms)	
Laplace / CEP	
Laplace / CSP	




1–12	
0.3	
9.8	
750	
77 \times 	
2,500 \times 	


13–24	
0.9	
21.4	
5,030	
235 \times 	
5,600 \times 	


25–48	
1.2	
38.8	
11,755	
303 \times 	
9,800 \times 	


49–96	
2.4	
59.0	
47,304	
802 \times 	
19,700 \times 	


 > 96	
4.5	
82.4	
107,024	
1299 \times 	
23,800 \times 	


Total, 2,534 windows (s)	
1.9	
54.1	
14,664	
271 \times 	
7,700 \times 	











6 Conclusion



CSP is deliberately minimal: it has a single forecast of the level of a series, the seasonal-naive
forecast. CEP replaces it by a pool of simple forecasters whose past errors, adapted to the series,
form the predictive distribution. The result is the strongest method on the benchmark. Among the
six methods compared on  232  datasets CEP has the best mean rank on both CRPS and the interval
score. It improves on CSP on  78\%  of datasets by CRPS and on  84\%  by interval score, with
intervals that are narrower and cover more often. It beats DeepNPTS, a trained neural forecaster,
on  88\%  of datasets by CRPS and on  95\%  by interval score. The gains hold on datasets
outside the development tiers and on data from outside the benchmark, and its point forecasts
are more accurate as well. CEP achieves this with no training, no learned parameters and a median
of  39  milliseconds per forecast on a single processor core. It shows how far the training-free,
conformal approach can be taken, and it sets the standard that a trained probabilistic forecaster
should be required to beat.




The evidence on Laplace is unambiguous. The claim that it “beats (almost) everything” is false.
On  228  datasets it loses to CSP, a baseline of a few lines of numpy code, on  60\%  by CRPS and
on  64\%  by interval score, and it loses to CEP on four datasets in five. Placed among all the
methods of the benchmark it ranks sixth of seven, behind elementary kernel samplers. Its intervals
are the widest of any method,  44\%  wider than CSP’s and  69\%  wider than CEP’s. Its point
forecast is worse than the seasonal-naive forecast on more than half of the datasets and is biased
low ( -0.24  in scaled units, against  -0.02  for CSP and CEP). It forecasts negative values for series that cannot be negative,
abandons seasonal cycles and, on some series, returns intervals fifteen orders of magnitude wider
than the data. From a cold start it is about  7{,}700  times slower than CSP and would need days of processor time
for a single pass over M4 or M5. Its seasonal anchor was taken from CSP without credit. The
published case for it rests on a handful of series chosen by its own author, scored one step ahead,
with interval width and the interval score left out. On this evidence Laplace is not a competitive
forecaster, and it should not be presented as one.






References



      
Aksu et al. (2024)

Taha Aksu, Gerald Woo, Juncheng Liu, Xu Liu, Chenghao Liu, Silvio Savarese,
Caiming Xiong, and Doyen Sahoo.


GIFT-Eval: A Benchmark For General Time Series Forecasting Model
Evaluation, 2024.


URL https://arxiv.org/abs/2410.10393.



      
Alexandrov et al. (2020)

Alexander Alexandrov, Konstantinos Benidis, Michael Bohlke-Schneider, Valentin
Flunkert, Jan Gasthaus, Tim Januschowski, Danielle C. Maddix, Syama Sundar
Rangapuram, David Salinas, Jasper Schulz, Lorenzo Stella, Ali Caner Turkmen,
and Yuyang Wang.


GluonTS: Probabilistic and neural time series modeling in Python.


Journal of Machine Learning Research, 21(116):1–6, 2020.


URL http://jmlr.org/papers/v21/19-820.html.



      
Angelopoulos et al. (2023)

Anastasios N. Angelopoulos, Emmanuel J. Candes, and Ryan J. Tibshirani.


Conformal PID Control for Time Series Prediction, 2023.


URL https://arxiv.org/abs/2307.16895.



      
Angelopoulos et al. (2024)

Anastasios N. Angelopoulos, Rina Foygel Barber, and Stephen Bates.


Online conformal prediction with decaying step sizes, 2024.


URL https://arxiv.org/abs/2402.01139.



      
Barber and Pananjady (2025)

Rina Foygel Barber and Ashwin Pananjady.


Predictive inference for time series: Why is split conformal
effective despite temporal dependence?, 2025.


URL https://arxiv.org/abs/2510.02471.



      
Barber et al. (2022)

Rina Foygel Barber, Emmanuel J. Candes, Aaditya Ramdas, and Ryan J. Tibshirani.


Conformal prediction beyond exchangeability, 2022.


URL https://arxiv.org/abs/2202.13415.



      
Cotton (2026a)

Peter Cotton.


Conformal seasonal pools: one good tool, 2026a.


URL https://conformalprediction.net/csp.html.


Web page, accessed 13 November 2026.



      
Cotton (2026b)

Peter Cotton.


laplace vs. CSP (Conformal Seasonal Pools), 2026b.


URL
https://github.com/microprediction/skaters/tree/main/benchmarks/comparisons/laplace-vs-csp.


Benchmark notes in the skaters repository,
benchmarks/comparisons/laplace-vs-csp, accessed 12 November 2026.



      
Cotton (2026c)

Peter Cotton.


skaters: online univariate distributional forecasting, including
the Laplace forecaster, 2026c.


URL https://github.com/microprediction/skaters.


Python package, version 0.16.0.



      
Gasparin and Ramdas (2024)

Matteo Gasparin and Aaditya Ramdas.


Conformal online model aggregation, 2024.


URL https://arxiv.org/abs/2403.15527.



      
Gibbs and Candès (2021)

Isaac Gibbs and Emmanuel J. Candès.


Adaptive conformal inference under distribution shift, 2021.


URL https://arxiv.org/abs/2106.00170.



      
Gneiting and Katzfuss (2014)

Tilmann Gneiting 
  - rev_ev_639bb82d5a78d71398c7c388 · wrk_774fc2265c49265fe1662d0e · parsed_fc40b39d3229384e1c9d2982 [48000, 55237): and Matthias Katzfuss.


Probabilistic forecasting.


Annual Review of Statistics and Its Application, 1:125–151, 2014.


10.1146/annurev-statistics-062713-085831.


URL https://doi.org/10.1146/annurev-statistics-062713-085831.



      
Gneiting and Raftery (2007)

Tilmann Gneiting and Adrian E. Raftery.


Strictly proper scoring rules, prediction, and estimation.


Journal of the American Statistical Association, 102(477):359–378, 2007.


10.1198/016214506000001437.


URL https://doi.org/10.1198/016214506000001437.



      
Gneiting et al. (2007)

Tilmann Gneiting, Fadoua Balabdaoui, and Adrian E. Raftery.


Probabilistic forecasts, calibration and sharpness.


Journal of the Royal Statistical Society: Series B (Statistical
Methodology), 69(2):243–268, 2007.


10.1111/j.1467-9868.2007.00587.x.


URL https://doi.org/10.1111/j.1467-9868.2007.00587.x.



      
Godahewa et al. (2021)

Rakshitha Godahewa, Christoph Bergmeir, Geoffrey I. Webb, Rob J. Hyndman, and
Pablo Montero-Manso.


Monash time series forecasting archive, 2021.


URL https://arxiv.org/abs/2105.06643.



      
Hallberg Szabadváry (2024)

Johan Hallberg Szabadváry.


Adaptive conformal inference for multi-step ahead time-series
forecasting online.


In Proceedings of the Thirteenth Symposium on Conformal and
Probabilistic Prediction with Applications, volume 230 of Proceedings
of Machine Learning Research, pages 250–263. PMLR, 2024.


URL
https://proceedings.mlr.press/v230/hallberg-szabadvary24a.html.



      
Hyndman and Koehler (2006)

Rob J. Hyndman and Anne B. Koehler.


Another look at measures of forecast accuracy.


International Journal of Forecasting, 22(4):679–688, 2006.



      
Koenker and Bassett (1978)

Roger Koenker and Gilbert Bassett.


Regression quantiles.


Econometrica, 46(1):33–50, 1978.



      
Lei et al. (2018)

Jing Lei, Max G’Sell, Alessandro Rinaldo, Ryan J. Tibshirani, and Larry
Wasserman.


Distribution-free predictive inference for regression.


Journal of the American Statistical Association, 113(523):1094–1111, 2018.


10.1080/01621459.2017.1307116.


URL https://doi.org/10.1080/01621459.2017.1307116.



      
Liu et al. (2026)

Guodong Liu, Yanfei Kang, Ren Miao, and Xiaoqian Wang.


Efficient conformal prediction intervals for time series: Online
PID-Expert aggregation, 2026.


URL https://arxiv.org/abs/2610.02777.



      
Makridakis et al. (2020)

Spyros Makridakis, Evangelos Spiliotis, and Vassilios Assimakopoulos.


The M4 competition: 100,000 time series and 61 forecasting methods.


International Journal of Forecasting, 36(1):54–74, 2020.


10.1016/j.ijforecast.2019.04.014.


URL https://doi.org/10.1016/j.ijforecast.2019.04.014.



      
Makridakis et al. (2022)

Spyros Makridakis, Evangelos Spiliotis, Vassilios Assimakopoulos, Zhi Chen,
Anil Gaba, Ilia Tsetlin, and Robert L. Winkler.


The M5 uncertainty competition: Results, findings and conclusions.


International Journal of Forecasting, 38(4):1365–1385, 2022.


10.1016/j.ijforecast.2021.10.009.


URL https://doi.org/10.1016/j.ijforecast.2021.10.009.



      
Manokhin (2026)

Valery Manokhin.


Training-Free Probabilistic Time-Series Forecasting with Conformal
Seasonal Pools, 2026.


URL https://arxiv.org/abs/2605.03789.



      
Nixtla (2026)

Nixtla.


statsforecast: Lightning-fast forecasting with statistical and
econometric models, 2026.


URL https://github.com/Nixtla/statsforecast.


ConformalSeasonalPool; documentation at
https://nixtlaverse.nixtla.io/statsforecast/docs/models/conformalseasonalpool.html.



      
Oliveira et al. (2024)

Roberto I. Oliveira, Paulo Orenstein, Thiago Ramos, and João Vitor Romano.


Split conformal prediction and non-exchangeable data.


Journal of Machine Learning Research, 25(225):1–38, 2024.


URL http://jmlr.org/papers/v25/23-1553.html.



      
Papadopoulos et al. (2002)

Harris Papadopoulos, Kostas Proedrou, Vladimir Vovk, and Alex Gammerman.


Inductive confidence machines for regression.


In Machine Learning: ECML 2002, volume 2430 of Lecture
Notes in Computer Science, pages 345–356. Springer, 2002.


10.1007/3-540-36755-1_29.


URL https://doi.org/10.1007/3-540-36755-1_29.



      
Qiu et al. (2024)

Xiangfei Qiu, Jilin Hu, Lekui Zhou, Xingjian Wu, Junyang Du, Buang Zhang,
Chenjuan Guo, Aoying Zhou, Christian S. Jensen, Zhenli Sheng, and Bin Yang.


TFB: Towards comprehensive and fair benchmarking of time series
forecasting methods.


Proceedings of the VLDB Endowment, 17(9):2363–2377, 2024.


10.14778/3665844.3665863.


URL https://doi.org/10.14778/3665844.3665863.



      
Rangapuram et al. (2023)

Syama Sundar Rangapuram, Jan Gasthaus, Lorenzo Stella, Valentin Flunkert, David
Salinas, Yuyang Wang, and Tim Januschowski.


Deep non-parametric time series forecaster, 2023.


URL https://arxiv.org/abs/2312.14657.



      
Shchur et al. (2025)

Oleksandr Shchur, Abdul Fatir Ansari, Caner Turkmen, Lorenzo Stella, Nick
Erickson, Pablo Guerron, Michael Bohlke-Schneider, and Yuyang Wang.


fev-bench: A Realistic Benchmark for Time Series Forecasting, 2025.


URL https://arxiv.org/abs/2509.26468.



      
Stankevičiūtė et al. (2021)

Kamilė Stankevičiūtė, Ahmed M. Alaa, and Mihaela van der
Schaar.


Conformal time-series forecasting.


In Advances in Neural Information Processing Systems,
volume 34, pages 6216–6228, 2021.


URL
https://papers.nips.cc/paper/2021/hash/312f1ba2a72318edaaa995a67835fad5-Abstract.html.



      
Vovk et al. (2005)

Vladimir Vovk, Alex Gammerman, and Glenn Shafer.


Algorithmic Learning in a Random World.


Springer, 2005.


10.1007/b106715.


URL https://doi.org/10.1007/b106715.



      
Wang and Hyndman (2024)

Xiaoqian Wang and Rob J Hyndman.


Online conformal inference for multi-step time series forecasting,
2024.


URL https://arxiv.org/abs/2410.13115.



      
Wilcoxon (1945)

Frank Wilcoxon.


Individual comparisons by ranking methods.


Biometrics Bulletin, 1(6):80–83, 1945.



      
Winkler (1972)

Robert L. Winkler.


A decision-theoretic approach to interval estimation.


Journal of the American Statistical Association, 67(337):187–191, 1972.



      
Xu and Xie (2021)

Chen Xu and Yao Xie.


Conformal prediction interval for dynamic time-series.


In Proceedings of the 38th International Conference on Machine
Learning, volume 139 of Proceedings of Machine Learning Research,
pages 11559–11569. PMLR, 2021.


URL https://proceedings.mlr.press/v139/xu21h.html.



      
Zaffran et al. (2022)

Margaux Zaffran, Olivier Féron, Yannig Goude, Julie Josse, and Aymeric
Dieuleveut.


Adaptive conformal predictions for time series.


In Proceedings of the 39th International Conference on Machine
Learning, volume 162 of Proceedings of Machine Learning Research,
pages 25834–25866. PMLR, 2022.


URL https://proceedings.mlr.press/v162/zaffran22a.html.



      
Zhang et al. (2024)

Jiawen Zhang, Xumeng Wen, Zhenwei Zhang, Shun Zheng, Jia Li, and Jiang Bian.


ProbTS: Benchmarking point and distributional forecasting across
diverse prediction horizons.


In Advances in Neural Information Processing Systems,
volume 37 of Datasets and Benchmarks Track, pages 48045–48082, 2024.


10.52202/079017-1523.


URL https://doi.org/10.52202/079017-1523.



    












  - rev_ev_32213c99b90dd75728037d99 · wrk_b78e88afc930540767aa979a · abs_a22546424c94e15d032039cc [0, 1817): We introduce a neural network-based framework for learning time series estimators through a process we term decision-theoretic pretraining. Analysts specify a generative world, a distribution over data-generating processes, and a target decision objective. A neural network trained on stratified simulations from this world approximates the corresponding optimal decision rule, yielding a neural estimator that provides forecasts, parameter estimates, predictive intervals, or model-selection for zero-shot inference on previously unseen time series. The joint specification of the generative world and objective enables the estimators to directly approximate process-level, finite-sample properties: near-optimal risk, bias control, minimax performance, and uniform calibration. Our experiments demonstrate that these neural estimators can outperform traditional baselines such as maximum likelihood estimation and model selection via AICc, for the same model structural model classes. Furthermore, even when trained purely on simulations of structural models, they achieve competitive or state-of-the-art forecasting accuracy on major real-world benchmarks, compared with statistical, neural or large pre-trained models. We illustrate the framework by addressing two longstanding challenges: finite-sample bias and miscalibration in AR(p) models, and the forecast combination puzzle. These applications highlight the approach's main advantage: its ability to approximate solutions to analytically intractable or computationally prohibitive time series problems, including complex structural equations or optimality criteria. Ultimately, by enabling explicit control over decision-theoretic trade-offs, the framework equips analysts with highly efficient estimation tools tailored to their specific analytical needs.

### NP-2 · 评审所需材料不足，尚不能作出新颖性判断

提出通过在堆栈级约束基函数实现可解释预测分解：将趋势堆栈置于季节性堆栈之前，趋势分支以低阶多项式基生成预测，季节性分支以傅里叶正弦、余弦基生成预测；结合双重残差连接，使趋势回溯分量先从输入中移除，并分别输出趋势与季节性部分预测。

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

- NP-1：文献比较评审预算已耗尽，尚不能作出新颖性判断。
- NP-1：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- NP-2：评审所需材料不足，尚不能作出新颖性判断。
- NP-2：Reviewer 提出补查请求；原始请求保留在来源 Review，本报告节点未执行补查。
- 被拒绝证据：card_ec69ea2f71739ed6a0803bbe: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_b31af8dac44e9c1ad71b06af: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- 被拒绝证据：card_9e9f0b8f015a23c311816f48: validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- NP-1：已记录检索执行：arxiv 成功 3 次、失败 0 次、未执行 0 项。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- NP-2：已记录检索执行：arxiv 成功 0 次、失败 1 次、未执行 2 项。存在检索执行失败，且未获得可供核验的绑定材料；不能据此推断无相关文献。以上仅为已记录的执行范围，不代表完整检索或新颖性裁定。
- 候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。
- 部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。
- NP-2 恢复停止：Search is technically blocked; provider switching and request retries belong to local correction, not task-level supplementation. This is not a no-match finding.

---

## 十二、附件及参考信息

### 缺失参考文献

本节点输入未记录该类条目；不代表已核实为无。

### 缺失 Baseline

本节点输入未记录该类条目；不代表已核实为无。

### 引用问题

本节点输入未记录该类条目；不代表已核实为无。

### 被拒绝证据

- card_ec69ea2f71739ed6a0803bbe：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_b31af8dac44e9c1ad71b06af：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year
- card_9e9f0b8f015a23c311816f48：validator.metadata.no_match: 来源项 0：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 0：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year; validator.metadata.no_match: 来源项 1：已返回的元数据候选中没有与本地文献匹配的记录；arxiv: 当前元数据核验未找到该文献; validator.metadata.identity_mismatch: 来源项 1：外部元数据与绑定文献的身份字段不一致；外部题录与本地文献字段不一致：year

### 检索到的文献

- Conformal Expert Pools: Training-Free Probabilistic Time-Series Forecasting Beyond Seasonality：[https://arxiv.org/pdf/2611.21267](https://arxiv.org/pdf/2611.21267)
- Koopman Generative Operators for Efficient Probabilistic Time-Series Forecasting：[https://arxiv.org/pdf/2611.04760](https://arxiv.org/pdf/2611.04760)
- The Simulacrum: Decision-Theoretic Pretraining for Near-Optimal Time-Series Forecasting and Inference：[https://arxiv.org/pdf/2606.27711](https://arxiv.org/pdf/2606.27711)
- CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting：[https://arxiv.org/pdf/2604.27840](https://arxiv.org/pdf/2604.27840)
- Faithful and Interpretable Explanations for Complex Ensemble Time Series Forecasts using Surrogate Models and Forecastability Analysis：[https://arxiv.org/pdf/2510.08739](https://arxiv.org/pdf/2510.08739)
- ReNF: Rethinking the Design of Neural Long-Term Time Series Forecasters：[https://arxiv.org/pdf/2509.25914](https://arxiv.org/pdf/2509.25914)
- PeakWeather: MeteoSwiss Weather Station Measurements for Spatiotemporal Deep Learning：[https://arxiv.org/pdf/2506.13652](https://arxiv.org/pdf/2506.13652)
- Movement Prediction-Adjusted Naive Forecast: Is the Naive Baseline Unbeatable in Financial Time Series Forecasting?：[https://arxiv.org/pdf/2406.14469](https://arxiv.org/pdf/2406.14469)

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
