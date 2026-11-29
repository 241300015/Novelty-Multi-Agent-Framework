# 全文已获取条件下的真实 Reviewer 测试

**全文登记后自动出现在菜单，Reviewer 实际读取了正文；但只读到第 9 页中途，最终判断仍引用旧摘要并复述目标论文，科学评判未通过。**

## 全文来源与实验边界

用户要求先获取本篇原文，假定 Researcher 已获取全文，再测试 Reviewer。
本次从 [arXiv v3](https://arxiv.org/abs/2302.06114v3) 获取《A Comprehensive Survey on Graph Summarization with Graph Neural Networks》，
版本与旧 SourceRecord 的 `2302.06114v3` 一致，保留版本限定的下载地址。

- [原始 PDF](../../../outputs/reviewer-fulltext-available-20261115/acquisition/2302.06114v3.pdf)：21 页。
- [全页提取文本](../../../outputs/reviewer-fulltext-available-20261115/acquisition/2302.06114v3.txt)：125,091 字符，没有按长度截断。
- 使用 PyMuPDF 对全部页面取文本；图像、公式和复杂排版不能保证完整表达为纯文本，原始 PDF 保留供核查。
- 仅在独立实验目录中，用现有 ReferenceStore/Artifact 契约登记同 Work、同 SourceRecord 的
  `extracted_text`，版本为 `arxiv:2302.06114v3`，来源明确标记为手工实验获取。
  没有生成虚假的 Researcher 阅读记录，也没有重新生成 Card、Evidence 或查新点。
- 本实验未调用生产 Researcher 的下载器，不能据此验收其获取决策、下载成功率或默认文本长度限制。

PDF、文本、逐页范围、源码与输入哈希见[结构化结果](results.json)和本地
[`source.json`](../../../outputs/reviewer-fulltext-available-20261115/source.json)。原工作流材料未修改。
完整 PDF、原文和调用日志留在忽略的 outputs 目录，不作为提交内容。

## 为什么以前没有全文选项

`ReviewerReaderTool.material_catalog()` 从 Card 的 Evidence 确定授权 Work/namespace，
再枚举该 Work 下已登记、可校验的文本 Artifact；不要求新正文 Artifact 已被旧 Evidence 直接引用。
原目录只有摘要，虽然 SourceRecord 有 PDF URL，URL 本身不能作为已保存的正文读取。

Researcher 原运行曾提供获取全文选项，模型选择跳过。Reviewer 的 Reader 是已有材料回读工具，
其菜单没有在线下载动作。本次登记正文后，无须修改 Reviewer 菜单代码，实际第二次请求自动出现：

```text
不读取，保留当前材料局限
读取 art_2a8d112d71656ac6135b7023（extracted_text, full, readable）
读取 art_865984a202a99e3cffb02868（abstract, full, readable）
```

模型选择正文。`full` 描述 Artifact 内容范围，不能当作模型已读完。

## 对照方法与实际执行

在同一会话顺序执行一遍新摘要对照、一遍全文可用处理。两组均使用已经剔除 Researcher 判断的生产路径，
原始 Card 输入、系统提示、模型参数和初始 schema 完全相同，差异为可用材料目录及其后续自然读取结果。
使用本地 `qwen2.5-7b-instruct`，temperature=0，max_tokens=8192；没有付费 API。

预算均为 14 次模型调用、12 次工具调用、96,000 读取字符、240 秒。
没有强制模型选择正文、继续读取或选择某个结论，没有额外注入人工挑选的章节。
单次配对不能提供统计显著性，也不能与上一轮多次输出变化混为稳定改善。

| 指标 | 新摘要对照 | 全文可用 |
| --- | --- | --- |
| 模型调用 | 4 次，全部成功 | 10 次，全部成功 |
| 实际读取 | 1,403 字符摘要 | 连续 6 段正文，每段 8,000 字符 |
| 正文覆盖 | 无正文可用 | `[0,48000)`，约 38.4%，至第 9 页中途 |
| 阅读停止 | 摘要读完 | 模型主动选择“结束阅读并重新评估” |
| 单卡状态 | reviewed / usable | reviewed / usable |
| F1 / F2 / F3 | supported / supported / unknown | supported / supported / supported |

共 14 次本地模型调用成功；没有 HTTP 错误、超时或上下文超限。
全文组第 8 次调用选择停止时，“继续读取正文”仍是有效选项；随后重评、最终输出正常完成。
结束时仍剩 48,000 读取字符、6 次工具调用预算，最终总调用数 10/14。
第 8 次请求输入为 15,796 tokens，输出预留 8,192，未达到本地 32,768 上下文窗口。
因此这次不能归因为预算强制截断或上下文溢出。

全文超过当前总读取预算，现有配置本来就不能读完全部 125,091 字符；但本次实际停止更早。
与 F2/F3 密切相关的 `GAE-based Approaches` 部分位于第 10 页、约 50,920 字符附近，
处在本次已读范围之后。此定位仅供实验后核查，没有注入模型请求；不能把未读内容当作模型判断依据。

## 结果核查：读了正文，但最终引用没有用上

[全文组原始评审](../../../outputs/reviewer-fulltext-available-20261115/fulltext/review.json)的整体说明仍是：

> 提出了基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络模型无法处理动态图的问题。

文献相关性说明还写成“介绍了……GSAERU模型的具体实现”。这仍然把目标论文论点混入参考综述的评审。

正文读取登记了 6 条新证据，但最终三项比较全部使用原来的两条摘要证据：

- F1 引用 `ev_c7a96388657521a79a07c819`：概括过去图总结的统计性目标，不能直接证明固定规模映射机制。
- F2、F3 引用 `ev_784b0ec3cafb01213967631a`：仅列举综述覆盖的方法类别，不能直接证明节点表征学习和重构误差训练细节。
- 三项均为 `supported + direct_statement + author_method`，没有引用新正文证据。

因此，证据 ID 与原文关联虽然通过，引用原文却不足以支持这些具体判断。
完整正文可能包含相关机制的讨论，也不能倒推本次引用正确、已读充分或方法归属于综述作者。

## 验证、产物及后续边界

- 两组实际请求的初始 Card 输入、系统提示、初始模型参数/schema 一致性检查通过。
- 全文目录可用性、全部六段读取与全页提取文本逐字匹配、连续范围、Artifact 哈希检查通过。
- 原始请求未变、历史材料快照未变、运行期间生产代码哈希未变。
- `git diff --check` 通过。没有修改生产代码，本轮未重跑单元测试或完整论文工作流；未调用 OpenAI 后端。
- [实验脚本](../../../scripts/run_reviewer_fulltext_available.py)、[结构化结果](results.json)、
  [全文组实际请求/响应](../../../outputs/reviewer-fulltext-available-20261115/fulltext/calls.json)。

本次验证了“正文可用 → 菜单提供 → Reader 真正回读”链路。
没有验证“读完整篇论文后判断是否改善”，因为模型没有读完整篇。
后续应分别讨论如何定位相关章节、何时结束阅读，以及最终判断如何对应已读证据；本轮没有顺带修改这些策略。
没有执行点级汇总或重新生成查新报告，没有修复 Researcher 的全文选择，也没有宣称解决 unknown 升级或文献编号关联。
