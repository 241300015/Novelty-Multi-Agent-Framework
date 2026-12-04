# 独立留出论文候选

用户已明确允许核查下面四篇公开出版版，对合格样本开展预登记后的同材料与实时配对。只向官方 GPT 提交题名、摘要、关键词、必要正文片段、检索证据和评测材料，只向 arXiv 提交检索式及文献标识。不发送 PDF。沿用累计 20 美元上限。由 AI 评阅并裁决，保留匿名材料与原票供后续人评。获准核查的四篇仍须分别确认资格。

### 登记前修订

初筛只检索了当时可查的部分历史。补扫未跟踪运行目录后，确认 Anchored 的 2604.05343v1 在 B 的 `run-d8157112780145e59f37733a7e238031` 中已经被读取、建卡和评阅。排除这篇，不另换样。预定对其余三篇按[研究方案](holdout-protocol.md)执行。下面保留初筛时点的判断和最初规模估算。

### 初筛时的记录

2026-12-04 按公开书目初筛。**4 篇待确认，批准纳入 0 篇。** [既有 17 篇](sample-history.md)均参加过评测。这一页只提供新的核查对象，未改变正式清单。没有下载候选 PDF、审读正文、评分、运行评测或调用付费接口。外部检索仅使用公开领域词、出版信息和论文标识。历史比对在本地完成。

## 备选出版版

领域按题名暂分。下表链接指向出版记录，许可针对表中正式出版版。页码是出版方的书目字段，实际输入页数待查。

| 方向 | 题名及出处 | 标识与许可依据 |
|---|---|---|
| 时间序列预测 | Fan Zhang 等，[TimeSAF: Towards LLM-Guided Semantic Asynchronous Fusion for Time Series Forecasting](https://aclanthology.org/2026.acl-long.1208/)，ACL 2026 长文，7 月，26267–26284 页 | `10.18653/v1/2026.acl-long.1208`。[ACL 出版许可](https://aclanthology.org/faq/copyright/)为 CC BY 4.0。同题同作者的[预印本](https://arxiv.org/abs/2604.12648)列入同源核查。 |
| 图分类 | Zehan Li 等，[SparsePool: A Graph Pooling Framework via Sparse Representation for Graph Classification](https://doi.org/10.3390/s26092627)，Sensors 26(9)，2026-04-23，文章号 2627 | `10.3390/s26092627`。文章版权声明链接至 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，另见[出版方政策](https://www.mdpi.com/authors/rights)。[书目索引](https://pubmed.ncbi.nlm.nih.gov/42122349/)另列 PMID `42122349`、PMCID `PMC13165812`。 |
| 序列推荐 | Jiawen Xie 等，[LOHRec: Leveraging Order and Hierarchy in Generative Sequential Recommendation](https://aclanthology.org/2025.findings-emnlp.977/)，Findings of EMNLP 2025，11 月，17968–17983 页 | `10.18653/v1/2025.findings-emnlp.977`。[ACL 出版许可](https://aclanthology.org/faq/copyright/)为 CC BY 4.0。 |
| 符号音乐生成 | Boyu Cao 等，[Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation](https://aclanthology.org/2026.findings-acl.1574/)，Findings of ACL 2026，7 月，31463–31476 页 | `10.18653/v1/2026.findings-acl.1574`。[ACL 出版许可](https://aclanthology.org/faq/copyright/)为 CC BY 4.0。同题同作者的[预印本](https://arxiv.org/abs/2604.05343)列入同源核查。 |

三项 ACL 书目均把 Association for Computational Linguistics 列为出版方，适用其 2016 年起的许可政策。按 [CC BY 4.0 条款](https://creativecommons.org/licenses/by/4.0/)保留署名、出处和许可链接，标注改动。登记时还要核对所取版本、第三方插图、音频、数据、附件和预印本的独立权利，以及拟用服务的处理权限。尤其要按 [SparsePool 版本记录](https://www.mdpi.com/1424-8220/26/9/2627/notes)固定具体文件。出版许可不能证明未参与调参。

## 本地历史核对

四篇在下列两处均未找到可确认的接触记录。**是否曾用于开发、选参或训练仍未知。** 以下截止点早于本名单。本次已接触公开书目，后续核查应单独记录这次接触。

| 范围 | 复核方法与覆盖 |
|---|---|
| 本分支 `c7b2ac643ab68172e94c1ec6a03e875274eb80e4` | 用 `git rev-list` 追溯全部父链，共 361 个提交。检查提交说明，用 `git ls-tree -rz --full-tree` 枚举各版普通文件路径，包括后来删除或改名者。按对象去重，跳过敏感路径涉及的 21 个对象后，用 `git cat-file --batch` 匹配 14,807 个 UTF-8 文本对象。 |
| 补充快照 `ebe1273b387ce6ebb3d0b0d70190c48c5f45e41e` | 只检查该提交说明、路径和快照，未遍历其父链。跳过敏感路径涉及的 8 个对象，匹配 12,754 个 UTF-8 文本对象。覆盖 `docs/experiments/cross-domain-generalization/` 全部 58 个文件，包括样本清单、目标标识索引、主试验及补跑的证据与引文记录。两个范围有重叠。 |

- 按名称排除环境文件、凭据、口令、私钥、令牌及认证目录等。文本扩展名为 `.md .py .json .jsonl .txt .xml .csv .ts .tsx .toml .yaml .yml .html .htm .rst .js .mjs .bib .tsv .ndjson`。识别常见 Unicode 转义、换行、HTML 实体和 URL 编码，再按 NFKC、大小写折叠和去标点空白匹配。
- 逐篇查完整题名、DOI、三项 ACL Anthology 编号或期刊后缀、题名冒号前的短名。另查 `LLM-Guided Semantic Asynchronous Fusion`、`Graph Pooling Framework via Sparse Representation`、`Leveraging Order and Hierarchy in Generative`、`Novel Paradigm for Long-Sequence Symbolic Music Generation`，以及 `2604.12648`、`2604.05343`、上表 PMID、PMCID 和 `1424-8220/26/9/2627`。本分支有 26 个对象在去分隔符后命中 `TimeSAF`。逐项检查词界，均为其他词语拼接。其余检索项未命中。
- 未对 PDF、图像和压缩包做内容检索，未核对新候选的字节散列。未检查其他工作树、外部服务记录、未跟踪材料或个人笔记。改题、译名、匿名稿、局部片段和未知别名可能漏检。题名和标识匹配的范围也无法覆盖模型预训练数据。

## 从待确认到预登记

1. 由样本负责人核对开发、调参、试跑、历史检索和人工接触记录，补查预印本、改题及衍生版本，逐篇签认并记录时间、依据和同源分组。同源版本只计一篇。已暴露或无法排除开发使用的样本暂不纳入独立留出。
2. 确认处理范围后，由与调参隔离的保管员取得指定出版版，核对更正、版本、署名和例外条款，登记来源、日期、文件 SHA-256、字节数、页数及可读性。核实可引用原件和截止日，保留未知项。不要把正式样本用于提示词或预算调试。
3. 按[正式预登记方案](evaluation.md)事先规定纳排、分层、补样和样本量依据，复核领域、语言、篇幅、证据密度和来源集中度。当前四篇题名均为英文，其中三篇由 ACL 出版。覆盖和统计把握度仍待论证。重复运行不能增加独立论文数。
4. 运行前冻结获准清单、排除记录、`min_holdout_papers`、试验矩阵、重复次数、配置版本、预算、失败分母、盲评和发布判据，登记散列及责任人。未满足条件时继续补样，不据此作发布判断。

## 工作量和费用

为便于安排，假设四篇都能纳入，只做整套系统对照。每篇两版、离线与实时两个阶段，每条件一次共 16 次整篇运行。每条件三次则为 48 次。其他消融和独立评审另计。离线阶段仍可能使用付费模型。无论重复多少次，这个例子都只有四篇独立论文。

[B 的实际用量与限额](b-live.md)差距较大。按其中每次 500 万 token 和最高单价作极保守预留，单次为 3.75 美元，不能同时给 16 次派发都留足该上界。后续可按顺序派发，在每次实发前扣除已用、未结清和其他预留，按实际计量释放剩余部分。这样可以给一次正常运行留足空间。若余额无法支持下一对，记录未运行条件和原因。不能事后只保留便宜或成功的组。

上述仅为规模估算。总上限仍是用户给出的 20 美元，包含已完成的试验。外发和评审范围依页首的后续授权。
