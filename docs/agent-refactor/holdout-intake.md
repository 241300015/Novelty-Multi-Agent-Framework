# 四篇配对论文的出版版与实际输入

2026-12-04 取得用户批准的四篇公开出版版。**登记前排除 Anchored**，其同源预印本已在 B 开发运行中被读取、建卡和评阅。其余三篇在下述范围内未见同类记录。四份 PDF 都能逐页提取文字，四份修订输入均能解析为 `PaperInput`。排除篇保留原件、选段和标注供复核，不计入配对。实际登记、运行与发布判断按[配对方案](holdout-protocol.md)分别核验。此次准备没有向模型派发评测、评分或调参。

## 出版版与署名

取件时间为 2026-12-04 15:17–15:18 UTC。页数和字节数来自实际 PDF。表中最后一列为逐页提取后去掉空白的字符总数，包含页眉、页码和文末材料。

| 目录 | 正式出处与取件地址 | 日期 | PDF 页数 | 字节 | 非空白字符 |
|---|---|---|---:|---:|---:|
| `timesaf` | Fan Zhang、Shiming Fan、Hua Wang，[TimeSAF: Towards LLM-Guided Semantic Asynchronous Fusion for Time Series Forecasting](https://aclanthology.org/2026.acl-long.1208/)，ACL 长文，26267–26284 页，[出版版 PDF](https://aclanthology.org/2026.acl-long.1208.pdf) | 2026-07 | 18 | 1,351,276 | 66,614 |
| `sparsepool` | Zehan Li、Xuemeng Zhai、Hangyu Hu、Jiandong Liang、Guangmin Hu，[SparsePool: A Graph Pooling Framework via Sparse Representation for Graph Classification](https://doi.org/10.3390/s26092627)，Sensors 26(9)，2627，[出版方更新版 PDF](https://mdpi-res.com/d_attachment/sensors/sensors-26-02627/article_deploy/sensors-26-02627-v2.pdf) | 2026-04-23，PDF 更新于 04-28 | 15 | 387,473 | 47,029 |
| `lohrec` | Jiawen Xie、Haiyang Wu、Deyi Ji、Yuekui Yang、Shaoping Ma，[LOHRec: Leveraging Order and Hierarchy in Generative Sequential Recommendation](https://aclanthology.org/2025.findings-emnlp.977/)，Findings of EMNLP，17968–17983 页，[出版版 PDF](https://aclanthology.org/2025.findings-emnlp.977.pdf) | 2025-11 | 16 | 1,212,354 | 50,573 |
| `anchored` | Boyu Cao、Lekai Qian、Dehan Li、Haoyu Gu、Mingda Xu、Qi Liu，[Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation](https://aclanthology.org/2026.findings-acl.1574/)，Findings of ACL，31463–31476 页，[出版版 PDF](https://aclanthology.org/2026.findings-acl.1574.pdf) | 2026-07 | 14 | 1,986,583 | 41,013 |

三篇会议论文由 Association for Computational Linguistics 出版，版权页与[ACL 许可说明](https://aclanthology.org/faq/copyright/)一致。SparsePool 版权归作者，MDPI 出版，首页及 [Crossref 出版记录](https://api.crossref.org/works/10.3390/s26092627)列出许可。四篇出版文本适用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。复用所选文本时随附此署名、出处、许可和下述改动说明。未把第三方图片、音乐、数据、代码、附件或其他版本的许可推定为相同。

MDPI 常规下载入口返回 403，改取出版方的公开静态文件。[版本记录](https://www.mdpi.com/1424-8220/26/9/2627/notes)列出 4 月 23 日初版与 4 月 28 日更新版。后者的生成时间与 HTTP 修改时间都吻合，后续 HTML 更新未列为新的 PDF。两个 PDF 字节数相同，散列不同。逐页比较提取文字，仅第一页署名联系区标点有差异。没有据此推断所有图形或底层对象都相同。初版仅在本地 `versions/mdpi-first/` 留作对照。核对出版记录及四项 DOI 的 Crossref 更新关系时，未发现需要另换输入的撤稿或勘误通知。

## 同源、日期与排除

- [TimeSAF 预印本](https://arxiv.org/abs/2604.12648)首次提交于 2026-04-14，[Anchored 预印本](https://arxiv.org/abs/2604.05343)首次提交于 2026-04-07。分别与同题同作者出版版归为同一工作。排除其所有版本、对应 arXiv DOI、镜像和附件。
- SparsePool 两个 PDF、[PMID 42122349](https://pubmed.ncbi.nlm.nih.gov/42122349/) 与 [PMC13165812](https://pmc.ncbi.nlm.nih.gov/articles/PMC13165812/) 合并。检索题名、短名及作者后，未另核实 SparsePool 或 LOHRec 的异题预印本。发现改题或镜像时仍须按作品识别。
- `same-source.json` 在本地列出题名、已核实标识、来源地址和已取 PDF 散列，供两组排除。空别名表表示尚无核实的异题。只凭题名和标识无法排尽改题、翻译和匿名版本。需在检索结果与最终引文处分别复核。
- 出版年按表中书目记录写入唯一的元数据字段 `publication_year`。ACL 仅取月级书目日期，会议日期、HTTP 修改时间和 PDF 生成时间不能单独确定首次公开日。同年、跨版本披露内容不明或出版先后待核时，保留时间限制。不得仅凭版本年份判定某一特征已经公开。

## 历史接触核查

[书目初筛](holdout-candidates.md)只核对了指定 Git 历史，明确留有未跟踪材料的缺口。本次在同一工作树补查后发现了实际接触记录。

| 目录 | 已知接触 | 登记前处理 |
|---|---|---|
| `timesaf` | 除本轮候选登记与准备，未发现出版版或已知预印本的历史使用 | 保留，同源各版排除出检索证据 |
| `sparsepool` | 未发现两个已取版本、题名或已知标识的既往开发记录 | 保留，只计一篇 |
| `lohrec` | 未发现出版版、题名或已知标识的既往开发记录 | 保留，继续留意改题稿 |
| `anchored` | 同源预印本已作 B 的对照材料 | 排除整项，包括出版版 |

**排除依据。** 在本地 `outputs/refactor/live-b-fb4/legacy/0002/dev-music-b-abstract/`，运行 `run-d8157112780145e59f37733a7e238031` 的 `references/list.json` 更新于 2026-12-04 12:30:50 UTC，早于本次取件。其来源记录 `src_c2379402dee29df60841e66a` 绑定 `2604.05343v1`，工作标识为 `wrk_3dfa4e03ad1a58d17e62e841`。可按下列顺序核对。

1. `research-runs/NP-1/T-1/attempt-1.json` 保留摘要读取和两段正文回执。正文字符范围为 `[0,15962)` 与 `[15962,31936)`。
2. `evidence-cards.json` 的 `validator_accepted_cards` 包含 `card_7474b49e08407f0cebc1db27`，绑定上述正文的两条证据。
3. `novelty-reviews.json` 的 NP-1 评阅含该工作和特征比较。已观察到开发阶段接触，无须假定它还被用于选参或模型训练。

**范围与局限。** 初扫在 `outputs/refactor/holdout-intake/history-results.json` 保留计数和路径。检查本树提交 `c6246bd42b236ac763af383daa360d473c9a86cb` 及其祖先，共 371 个提交的可达对象，再查 `ebe1273b387ce6ebb3d0b0d70190c48c5f45e41e` 的单个快照。按对象代表路径和扩展名筛选。两处依次检查 15,042 份文本与 19 份 PDF、81 份新增文本。另扫本树 `outputs/` 的 584,257 份文本、661 份带 PDF 文件头的材料。按字节去重后，成功检查 91,719 份文本、160 份 PDF。另有三种带 PDF 文件头的内容无法打开，复查均为测试目录里不足 20 字节的占位件。检索题名、短名、标识、文件散列和摘要片段。29 个命中中，7 个是候选清单及副本，22 个都来自上述 B 开发目录。

[补查脚本](check_holdout_history.py)另查题名后段、摘要与方法摘段中的连续字符、数据库文件中能直接辨识的文本。两次筛查的扩展名和敏感路径排除略有不同，计数不相加。本次 `history-followup.json` 的 Git 范围含 15,037 项文本类文件、19 份 PDF 和补充快照的 81 项文本。工作树输出含 586,020 项文本类文件、666 个 PDF 路径、922 个数据库路径。合计按内容去重 93,798 项，含上述三件无法提取的测试文件。仍只命中同一批 29 个位置，B 目录中的命中均指向 Anchored。另查 `outputs/refactor/tmp/` 下 7 个 `legacy-*`、`fb4-e2e.*` 目录，7,371 项按内容去重为 2,867 项，没有命中，记录在 `history-temp-runs.json`。

三份核查记录均在本地取件根目录。可以运行下方补查命令生成新的核查结果。固定的是 Git 截止点，当前输出目录会继续变化，需将新结果与当时记录分别保存。

检查跳过敏感路径、符号链接、本次留出准备目录、其余临时目录和部分缓存。没有逐表恢复数据库，不覆盖被拆分、压缩或编码后无法直接匹配的记录。未遍查图像、压缩容器、其他工作树、外部服务、个人笔记或模型训练数据。未知别名、译文、脱离题名的小片段和未保存的接触仍可能漏检。三篇的结论限于已查范围，不能据此证明完全独立。四篇在本次取件、选段和预标环节的接触均应保留。

## 两组可用的目标材料

对纳入篇，两组共用下表中的修订输入，各自提点。只提供题名、英文原摘要、印出的关键词、标明页码与节号的正文摘段和出版年。保留系统所需的文件标识。没有预填贡献点、参考答案、评分或对照文献。署名栏、联系方式、作者单位、全文、图表、附录及参考文献表不进入该输入。原文中的普通文献引用仍保留。页面编号从 PDF 首页 1 开始。

| 目录 | 摘要字符 | 正文字符，含标记 | 正文所在 PDF 页 | 段数 | 核对时的限制 |
|---|---:|---:|---|---:|---|
| `timesaf` | 1,512 | 6,675 | 2、4–6 | 9 | 区分分阶段汇聚与回注。门控标量跨模态共享，部分更新式省略。 |
| `sparsepool` | 1,412 | 8,096 | 2–8 | 8 | 共现分母有文字说明。列和性质保留作者归属，核对推导需原式。 |
| `lohrec` | 1,529 | 8,684 | 2–6 | 10 | 平滑参数有层下标，实验统一取 0.1。区分训练替代项及一步、两阶段排序。 |
| `anchored` | 1,501 | 9,004 | 2–6 | 10 | 区分环内训练与两环分别训练。末页主要为图，只有 64 个非空白字符。 |

仅 SparsePool 有明列的英文关键词，照录四项，包括原列的 quantum computing。未给其余三篇推断关键词。摘要按首页核对，另比对 ACL 出版页或 SparsePool 的 Crossref 摘要。统一处理连字、分行、断词和空白。LOHRec 恢复出版网页漏掉的一处句间空格，把含账号的代码库地址明确标为省略，保留其余摘要。

### 选段经过

1. 先按论文结构选取引言中的整组贡献说明、方法总览和各操作子节中说明输入、操作与输出的一至数段。按出版顺序保留原文，标明跳段。没有按评测结果选句。首版在查看目标草稿前固定。
2. 登记前对照目标草稿，发现四篇都遗漏了实现步骤或条件。随后按同一规则保留首版全部原文选段，并补充说明操作、训练目标及适用约束的连续段落。若实现小节才交代损失函数，也取对应原句。保留原贡献清单内的实验表述。跳过大段背景、相关工作、无关超参、结果表和重复说明。负责准备的 AI 助手按版面选定块号，随后用[固定坐标脚本](prepare_holdout.py)复现。修订时已经看过目标草稿，选材会影响可见证据和任务难度。
3. 排版丢失的上下标、分数和符号可能有歧义。省去无法可靠恢复的展示公式，保留的公式提取另加提示。两组及评阅只按实际可见文字认定支持。PDF 可用于检查转写和定位，不把不可见的公式细节当作应答要求。可供后续读取不等于模型已读，实际覆盖以轨迹为准。

## 文件与复核

本地根目录为 `outputs/refactor/holdout-intake/`，每篇使用表中的目录名。该目录由 Git 忽略。下表列出文件内容的 SHA-256，登记时使用修订版。

| 目录 | 出版版 `paper.pdf` | 修订版 `paper-input.json` |
|---|---|---|
| `timesaf` | `fd88c01a8a23b7ac2e8ba4c4a31295233f2c302294857067f9d43bb3400f7f77` | `b98106d32c0b7a0977a5b569bbde29b38af8df66a23310b1f7b08a25b90d1dbc` |
| `sparsepool` | `1c03d7160f1fde78eeb19d075917b9914dfac6bc3b7281cd0f3095ac357bec40` | `03e8ef40acbcb1cda629d6c1d3d76166a2547b3e9bb5ddd436fd8fbbfdaffa0f` |
| `lohrec` | `48d2483e62beeecb25128bbbe97613bf381f2e9205725750d304bfa50c69477e` | `b8ab480d9a361bd8d38f5e6d60f8a7905c68eb4c6e28f3b2fff09cc819659a16` |
| `anchored` | `acc4a16cfcfcf688c0c2eae86f808e099ed40fb23be0aab3a877df1a6eaef470` | `75a02c96f094fbaaaaeee1560bb01e3ba2addf86af4d95cf95a2f3b77770b087` |

- `source.json` 保存实际网址、抓取时间、HTTP 文件标记、字节数和页数。`pages.json` 保存 PyMuPDF 1.28.2 逐页提取结果、原块号及坐标。提取成功不能保证公式、图像或阅读顺序无损。
- `selection.json` 对每段记录原块序列、规范化后的字符区间和改动。下标从零起，右端不含。字符串为插入提示，空值为标记过的间隔。用页码、块号和坐标即可回到 PDF 核对。首版输入及其依据留在各目录的 `versions/first-selection/`，首版完整指纹也写在脚本和修订记录中。
- 在有原件和取件记录的工作树根目录，用第一条命令逐字节复验。去掉 `--check` 可补建缺失的派生文件。遇到已有不同内容会停止。重新下载时另记当次来源与时间、`resolved_url`、`sha256`、`bytes` 和 `pages`，核对版本和散列，不能沿用旧取件时间。第二条命令将补查结果写到标准输出。两条命令均不访问网络。

```bash
PYTHONDONTWRITEBYTECODE=1 PYTHON_DOTENV_DISABLED=1 PYTHONPATH=backend/src:. \
  python docs/agent-refactor/prepare_holdout.py --check

PYTHONDONTWRITEBYTECODE=1 python docs/agent-refactor/check_holdout_history.py
```
