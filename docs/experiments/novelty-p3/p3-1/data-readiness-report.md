# NOVELTY-P3-1C V1.1 数据就绪报告

**验收日期** 2026-12-07（北京时间）

**工作范围** Track C 离线素材与 SQLite FTS5 可行性验证

**Gate 2** 通过

| 验收项 | 结果 | 依据 |
| --- | --- | --- |
| P3-1C-A01 | 通过 | 已核实 WSL 下载目录及原生 ext4。路径由 `NOVELTY_DATA_ROOT` 提供，所有资料文件与数据索引均在 Git 工作区外。 |
| P3-1C-A02 | 通过 | Kaggle Cornell arXiv v315 全量归档及解压文件通过完整性校验。扫描 3,283,256 条记录，版本和字段异常见下。 |
| P3-1C-A03 | 通过 | 3 篇通过初版与公开讨论核验，1 篇主候选及 2 篇备选已落盘。 |
| P3-1C-A04 | 通过 | FTS5 冒烟全部通过，验收范围包括日期边界、布尔组、短语、稳定排序和 Top-8。 |

## WSL 存储与数据版本

Ubuntu 24.04.4 LTS（WSL2）已使用 `~/download` 存放现有 Novelty 下载归档。新建 `~/download/novelty`，初始可用空间约 803 GiB，索引实测位于原生 ext4。所有路径相对于 `NOVELTY_DATA_ROOT`。原始 ZIP 和全量 JSONL 均为只读文件模式 `0444`。

| 文件 | 相对路径 | 字节 |
| --- | --- | ---: |
| Kaggle 原始 ZIP | `arxiv/raw/kaggle-arxiv-v315.zip` | 1,914,064,983 |
| 全量元数据 JSONL | `arxiv/metadata/kaggle-arxiv-v315.jsonl` | 5,776,821,150 |
| SQLite 样本索引 | `arxiv/index/kaggle-arxiv-v315-cs.CL.sqlite3` | 309,907,456 |

归档于 2026-12-07 14:02（北京时间）取得。下载请求将版本锁定为 v315。首条连接读超时后，从本地已有 1,275,068,416 字节处续传。整包 CRC32C 与服务端 `fFx/bA==` 一致，解包过程校验 ZIP 条目 CRC。归档、元数据及索引 SHA-256 见 [数据清单](data_manifest.json)。CC0 1.0 适用于该数据集的元数据。引用数据时保留 Cornell arXiv、Kaggle 数据集、版本及获取日期。论文全文的许可应按其来源单独核实。[Kaggle 数据卡与许可](https://www.kaggle.com/Cornell-University/arxiv?select=arxiv-metadata-oai-snapshot.json) · [v315](https://www.kaggle.com/datasets/Cornell-University/arxiv/versions/315)

全量 JSONL 的 3,283,256 行均解析为对象。扫描了 arXiv ID、标题、摘要、学科、作者、`versions`、`update_date` 和 DOI。DOI 有值 1,350,896 条，缺失或空白 1,932,360 条。版本号不连续 1,406 条，版本时间未按版本号单调排列 48 条。这些记录保留在全量文件中。样本索引覆盖学科列表含 `cs.CL` 的记录，包括交叉列类。127,170 条匹配该条件，16 条因版本号不连续无法安全取得日期资格，最终入库 127,154 条。

## FTS5 与时间资格

以 Python 3.12.3 自带的 SQLite 3.45.1 实测。FTS5 使用 `unicode61` 对标题及摘要分词，严格过滤 `v1 UTC 日期 < 2024-09-27`，按 v1 UTC 日期降序和 arXiv ID 二进制升序排列，最后截取 Top-8。本次日期是冒烟参数。全量扫描和记录写入耗时 53.86 秒，FTS5 重建、完整性检查与提交耗时 5.83 秒，总用时 59.69 秒。查询在同一 SQLite 连接上预热后各执行 25 次，耗时包含 SQL 执行和取回八条记录。

| 检查 | 截止日前命中数 | Top-8 | 中位耗时 | P95 |
| --- | ---: | ---: | ---: | ---: |
| 短语 `"retrieval augmented generation"` | 565 | 8 | 5.94 ms | 6.64 ms |
| 布尔组 `("retrieval augmented generation" OR RAG) AND ("large language model" OR "large language models")` | 464 | 8 | 8.83 ms | 9.45 ms |

两项查询都额外用最近命中日 2024-09-26 验证了严格边界，各排除该日的 2 条同日匹配。短语检查逐条核对同字段的相邻词。布尔组检查把两组分别查询，再用结果交集校验组合查询。两项 Top-8 均与全集独立排序后取前八一致。

Kaggle 的 `versions[*].created` 提供提交时间，`update_date` 提供更新日。索引以 v1 日期为时间资格和排序代理。首次宣布日期受 arXiv 发布日程影响，快照没有独立的该字段。arXiv Web 的 `-announced_date_first` 使用首次宣布日期。[arXiv 高级检索](https://arxiv.org/search/advanced) · [arXiv 公布日程](https://info.arxiv.org/help/availability.html)

69,670 条入库记录满足样本日期资格。其中 5,211 条存在截止日之后的最后版本，35 条的最后版本恰在截止日，6,114 条记录的 `update_date` 在截止日或更晚。集合重叠。版本历史能标记潜在后期修订，标题和摘要仍来自 v315 的当前值。更新日信号可能来自其他字段变化，无法证明历史标题或摘要逐字可用。正式活动的论文材料和可用性规则待后续冻结。

## OpenReview 候选与初始全文核验

最终保留 1 篇主候选与 2 篇备选。通过官方 `openreview-py` 的 API v1 会话读取公开论坛 Notes 和 References。按 `referent`、`forum`、`original` 和 `Blind_Submission` 邀请核对来源，在会议全文投稿截止前选择最早的公开含 PDF Reference，并从 `/references/pdf?id=<revision_id>` 下载该版本。以下时间为引用记录的 `tcdate`（UTC），与论坛公开日和摘要记录的创建时间分别登记。[API v1](https://docs.openreview.net/how-to-guides/data-retrieval-and-modification/data-retrieval-for-api-1-venues) · [ICLR 2020 投稿截止](https://iclr.cc/Conferences/2020/Dates) · [ICLR 2023 投稿截止](https://iclr.cc/Conferences/2023/AuthorGuide)

| 角色 | 论文 | 评审 / 作者回复 / 总公开回复 | 最早公开 PDF 引用 | PDF 页数 |
| --- | --- | ---: | --- | ---: |
| 主候选 | [Generate rather than Retrieve: Large Language Models are Strong Context Generators](https://openreview.net/forum?id=fB0hRu9GZUS) | 4 / 16 / 23 | `VPkXvSt1he` · 2022-09-15 20:21:21 UTC | 22 |
| 备选 | [Internet-augmented language models through few-shot prompting for open-domain question answering](https://openreview.net/forum?id=hFCUPkSSRE) | 4 / 5 / 12 | `bSkr2MsBx` · 2022-09-28 20:54:05 UTC | 24 |
| 备选 | [Generalization through Memorization: Nearest Neighbor Language Models](https://openreview.net/forum?id=HklBjCEKvH) | 3 / 8 / 18 | `HyDT-YOPH` · 2019-09-25 05:57:18 UTC | 12 |

三份初版均已核对题名、匿名投稿标头、页数及 SHA-256。每篇保存了公开 Submission、Official Review、作者回复及 Decision。三篇的公开记录均未显示独立 Meta-Review；作者回复通过论坛评论保留。GenRead 的四份评审对先生成上下文再回答的核心方法理解一致，初版即列出了 DPR、BM25、Contriever 和 FiD 等对照。其审稿讨论用于后续人工或教师核验，当前阶段未建立参考标签。将主候选初版上传日代入样本索引的 UTC 日期资格检查时，两条冒烟表达式分别命中 11 条和 0 条，表明查询覆盖随截止日改变。该检查只用于暴露样本覆盖限制。

首轮 API v2 的三篇 ICLR 2025 论文有充分公开讨论，公开 Edit 只提供后期修订或终稿，因此保留为初筛记录。API v1 的 ReAct 取得初版和三条公开评审，总共只有四条公开回复，未达讨论门槛。[ICLR 2025 全文提交规则](https://iclr.cc/Conferences/2025/AuthorGuide) · [跨年份材料可用性审计](https://arxiv.org/html/2610.31791v1#A2.SS2)

OpenReview 条款在其适用范围内将元数据列为 CC0 1.0，将公开评论列为 CC BY 4.0。引用评论时保留签名、论坛来源与许可，并标示改动。三份初版 PDF 的 Reference 未发现明确许可字段，记录为未知，保留稿件来源及作者署名信息，当前文件仅用于 WSL 本地核验。进一步分发或上传外部模型前核实对应版本的许可。[OpenReview 使用条款](https://openreview.net/legal/terms)

## 资料访问边界

原始讨论记录、修订证据和论文 PDF 放在 WSL 下载目录的 `openreview/`。本次验证了 `openreview/`、`openreview/discussions/`、`openreview/submissions/` 及本地 `manifests/` 为 `0700`。公开讨论和 PDF 文件为 `0600`。该权限保护不同 OS 用户之间的读取，同 UID 运行的进程可以读取。

后续 Runner 应由独立评分进程在单独的 OS 用户或容器中挂载讨论、参考标注及初始 PDF 归档。待测 Agent 只获得任务指定的输入论文与批准的检索材料。Agent 及其工具进程仅挂载白名单文件，不继承评价侧根路径或登录凭证，工具和网络配置应阻断对该评价资料及其公开评审入口的直接读取。后续验收应从 Agent 和评分器的真实运行身份验证读取权限。当前工作只落实本地目录权限和路径隔离设计。

## 复现

从 Track C 仓库根目录运行以下命令。Python 3.12 自带 SQLite 且启用 FTS5。OpenReview 使用官方 `openreview-py==2.10.0`。本次用 `pypdf==7.3.0` 复查所选初版的页数、匿名投稿标头与正文题名。

```bash
export NOVELTY_DATA_ROOT="$HOME/download/novelty"
python3 scripts/benchmark_data/fetch_arxiv.py 315 \
  --expected-sha256 6121c3977b5c320a2b2e1a18db2688bff4c0ac7bbb755933236e12eb95298c8d
python3 scripts/benchmark_data/smoke_arxiv_fts.py 315 --category cs.CL \
  --cutoff 2024-09-27 --repeats 25
python3 -m venv /tmp/novelty-openreview
/tmp/novelty-openreview/bin/python -m pip install openreview-py==2.10.0
/tmp/novelty-openreview/bin/python scripts/benchmark_data/fetch_openreview.py --api-version 1
```

OpenReview 仅从已公开的论坛记录和修订引用落盘。脚本在本机终端使用官方客户端登录，凭证不写入命令行、清单或仓库。用于支持 Gate 2 的证据限于此次素材准备工作。
