# 候选论文的本地筛查

2026-12-04 核对了[候选清单](evaluation-samples.json)中的全部 17 份 PDF。文件名、字节数、SHA-256 和页数逐项相符。401 页均能在本地渲染，17 篇均有可抽取文字和参考文献标题。本次筛查没有联网、上传论文、调用模型或给论文评分。

**17 篇均已参加过评测，独立留出可用 0 篇。** [历史核查与逐篇对照](sample-history.md)保留了本分支初查，并补查了另一段历史中的跨域试验。17 份输入的完整散列全部吻合，均有实际派发和回包。14 篇至少有一份结构化报告。03、08、14 虽无报告，也已作为目标处理。A 的运行直接促成读取预算调整，B 曾用于流程调试。其他论文是否直接用于选参仍需另证。建议另选独立样本，将这批论文在许可范围内用于历史对照、开发或回归。本文供[正式预登记](evaluation.md)选样，不改变清单中的候选状态。

## 题名与分层

题名据首页核对，合并换行、连字并统一部分大小写。领域是按题名给出的粗分类。编号用于本页和历史核查对照，冻结时使用清单中的完整散列。

| 编号 | SHA-256 前十位 | 领域 | 题名 |
|---|---|---|---|
| 01 | `5e07ac111c` | 遥感 | Land Use and Land Cover Classification Using Deep Learning Techniques |
| 02 | `f2073d82c9` | 活动识别 | Understanding and Improving Deep Neural Network for Activity Recognition |
| 03 | `c040a7a0e9` | 网络安全 | Learning to Detect: A Data-driven Approach for Network Intrusion Detection |
| 04 | `e48e4c27e4` | 推荐系统 | LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation |
| 05 | `09878c6971` | 时间序列 | N-BEATS: Neural Basis Expansion Analysis for Interpretable Time Series Forecasting |
| 06 | `1f4c30fa6b` | 计算机视觉 | MobileNetV2: Inverted Residuals and Linear Bottlenecks |
| 07 | `679693f04a` | 医学影像 | Attention U-Net: Learning Where to Look for the Pancreas |
| 08 | `ec18ff97ca` | 事实核查 | Connecting the Dots Between Fact Verification and Fake News Detection |
| 12 | `0e8e9ad710` | 交通预测 | DDP-GCN: Multi-Graph Convolutional Network for Spatiotemporal Traffic Forecasting |
| 13 | `c45e1aba17` | 语音识别 | Predicting Detection Filters for Small Footprint Open-Vocabulary Keyword Spotting |
| 14 | `8310bc2f2c` | 表格学习 | TabNet: Attentive Interpretable Tabular Learning |
| 15 | `8e72d2b3a2` | 音乐生成 | Music Transformer: Generating Music with Long-Term Structure |
| E | `524f351c7d` | 文本理解 | Evaluating Character Understanding of Large Language Models via Character Profiling from Fictional Works |
| A | `1fa48a8cb5` | 图学习 | 面向大规模动态图的图神经网络优化机制研究 |
| B | `82580951df` | 音乐生成 | 面向长序列和音乐结构建模的生成模型研究 |
| J | `8858ba12ca` | 情感分析 | 基于注意力网络的情感分析中的对比句处理 |
| S | `17b1c16ddf` | 遥感 | 基于深度学习的四川盆地丘陵区县域耕地遥感识别研究 |

按 PDF 物理页数作描述性分组，5–10 页有 7 篇，11–30 页有 6 篇，超过 30 页有 4 篇。领域主要集中在机器学习及其应用。这些分布只描述既有样例。正式留出集应按新候选的领域、语言、篇幅和证据核查结果重新分层。

## 可读性与参考线索

页号从 PDF 第一页起算，包含封面、空白页和附录。字量为全部页面抽取文本经 Unicode NFKC 规范化后，字母、汉字和数字等字母数字字符的总数。低字页每页少于 100 个此类字符。疑字统计替换字符和私用区字符，供优先抽查。

参考首页取第一个独立的参考文献标题。连续号取此后行首方括号编号从 1 连续出现的最大编号，缺号即止。横线表示未检出从 1 开始的序列。年行统计标题之后最多 80 个非空、非标题行中含 1900–2099 年份的行数，分母为实际窗口行数。

| 编号 | 页数 | 字量 | 低字页数 | 疑字数 | 参考首页 | 连续号 | 年行 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 01 | 53 | 52501 | 2 | 12 | 44 | — | 42/80 |
| 02 | 10 | 25828 | 0 | 3 | 9 | 29 | 25/80 |
| 03 | 6 | 25033 | 0 | 0 | 6 | 23 | 27/80 |
| 04 | 10 | 46469 | 0 | 0 | 10 | 48 | 35/80 |
| 05 | 31 | 72092 | 0 | 0 | 10 | — | 33/80 |
| 06 | 14 | 41596 | 0 | 8 | 9 | 48 | 15/80 |
| 07 | 10 | 32148 | 0 | 0 | 9 | 39 | 32/80 |
| 08 | 6 | 17937 | 0 | 0 | 5 | — | 40/70 |
| 12 | 24 | 46919 | 0 | 5 | 20 | 61 | 29/80 |
| 13 | 5 | 20977 | 0 | 0 | 5 | 26 | 24/80 |
| 14 | 13 | 42557 | 0 | 0 | 12 | — | 35/80 |
| 15 | 14 | 36694 | 0 | 0 | 9 | — | 24/80 |
| E | 22 | 64061 | 0 | 0 | 9 | — | 22/80 |
| A | 90 | 57854 | 13 | 18 | 73 | 91 | 32/80 |
| B | 74 | 48990 | 13 | 236 | 61 | 85 | 28/80 |
| J | 7 | 23477 | 0 | 227 | 6 | 29 | 22/80 |
| S | 12 | 23547 | 0 | 0 | 10 | 32 | 25/80 |

- 逐页以 36 dpi 灰度渲染，关闭批注，未用 OCR。382 页有字母数字字符。余下 19 页均呈单色，集中在 A 的 10 页和 B 的 9 页。28 个低字页中包含上述 19 页。01 的低字页为第 4、50 页。脚本逐篇输出页号。
- 建议先人工对照 J 和 B 的字形、栏序、页码与参考条目。少量疑字可能来自符号或脚注，零疑字也不能保证表格、公式和阅读顺序正确。可渲染仅说明解析器能生成页面。
- 17 篇的参考窗口均有年份线索。分栏、双语重复、附录和非编号格式会影响计数。连续号和年行不能直接换算为参考条目数。PDF 内嵌文件清单均为空。没有逐条查验被引作品的原文、版本、日期或许可。
- 字量和年行只可作为抽取负担与参考线索的代理。**证据密度仍未知。** 正式分层前应由评审按固定抽样规则核对原件，记录有可定位支持的特征数、核对的特征总数和无法取得原件的数量，保留未知项。

## 重复与历史使用

17 个文件散列和 17 个规范化全文散列均不同，首页题名也各异。全文散列按页拼接 NFKC、大小写折叠后保留的字母数字字符。此检查不能排除改题、不同版本、译文或内容重叠。01 与 S、15 与 B 等同领域论文仍应核对来源和版本关系。

本表保留首次筛查的范围，仅检查本工作树的 `docs/experiments`。脚本比较同大小 PDF 的完整散列，将历史 `paper.json` 的规范化题名与候选首页匹配，再按匹配到的 `paper_id` 数 `report.json` 文件。两篇命中均复核了题名。下列数量按文件计，可能包含多次运行、归档或测试副本，不能当作独立实验数。

| 候选 | 同字节历史 PDF | 同题输入文件 | 关联报告文件 | 已知使用痕迹 |
|---|---:|---:|---:|---|
| A | 3 | 63 | 52 | `MF2033k6lC` 与 `paper-1fa48a8cb5d121220ba897a0` 指向同题。可查 `20260915_184612/01_arxiv/MF2033k6lC/report.json` |
| B | 0 | 1 | 1 | 同题输入标识为 `MG19333vrw-debug-full-20260907`。可查 `20260917_005448/runs/full/0002/MG19333vrw-debug-full-20260907/report.json`。此表的 0 仅指没有同字节 PDF 副本。另一次前端试验清单保存了相符的完整输入散列 |
| 其余 15 篇 | 各 0 | 各 0 | 各 0 | 在上述匹配范围内未发现记录 |

[样例说明](../../examples/paper-samples/README.md)还记录了 A 的重复副本已移除，B 有一个随附的结构化输入，含 85 条参考记录。它们均不增加论文数。上表未检索提交说明、配置修改或其他论文书目。表中的零只适用于该目录。本分支截至 `b5b06f5d0` 的初查只确认 A、B 直接作为目标，04、15 有间接接触记录，另 13 篇仅见样例与筛查。补查 `ebe1273b3` 的跨域试验后，全部 17 篇均有直接使用证据。详见[两次核查范围及运行分组](sample-history.md)。

正式冻结前，应逐篇登记许可依据和允许的处理范围、历史接触与调参核查人、原件核对结果、同源分组、纳入或排除理由。缺少依据时保持待核，避免同源版本跨入开发集与保留集。

## 本地复算

使用仓库根目录和已有 Python 环境运行[筛查脚本](../../scripts/screen_paper_samples.py)。它只打印结构化指标、文件标识与散列。清单、文件字节或页数变化会中止。题名和领域仍需人工复核。

```sh
python scripts/screen_paper_samples.py
PYTHONPATH=backend/src:. python -m pytest -q tests/test_sample_screening.py
```

本次使用 PyMuPDF 1.28.2 和 Unicode 14.0.0。候选清单文件 SHA-256 为 `fe49fa2b35157362c19d0f8518382fff482211be410d8a70a1553ea13f8b4323`。解析器版本、清单或历史目录变化后应重新核对表格。
