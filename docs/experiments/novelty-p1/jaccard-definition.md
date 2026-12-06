# 历史 Jaccard 的统计口径

出处为 `de85447f:docs/experiments/cross-domain-generalization/REPORT.md:115`。同页报告中的 0.051、0.056、0.093 对应 S13、S15、S17 各自的第 2／3 次 Luna FB4 运行。两次的输入 PDF 哈希相同、模型调用额度同为 420，并且都完成报告。这个“P2”是跨域实验的分组号。

## 比较范围

计算单位是同一查询论文的一对完整工作流运行。每边将各创新点和任务的已观测作品合并为一组，包含实际发生的补检。脚本不先计算创新点 Jaccard 再求均值，不把参考文献表整体计入候选，也没有将三对数字平均后当作报告结果。

历史脚本先把作品句柄映射到稳定身份。可唯一解析的 arXiv 身份优先，去除版本后缀后保留作品号。唯一 DOI 是后备，规范为小写。身份歧义或无法解析的记录按本地句柄另计，不进入跨运行集合。标题只用于其他审计用途，未用于这里的集合身份。六次目标运行的三类集合全部解析为 arXiv 作品号，未解析计数均为 0。对稳定身份字符串取 SHA-256，再按集合去重。`scripts/cross_domain/source_audit.py:68–92,156–165`、`evidence_audit.py:31–33,440–445,478–495`、`stability.py:44–74,103–116`。

| 原始字段 | 本次核查的统计边界 |
| --- | --- |
| `candidate_works` | 工作流候选审计的 `tasks[].candidates`，为空时回退到各任务 attempt 的 `candidate_audit`。对应历史可见的 \(R_{candidate}\)。 |
| `read_works` | Reader 来源命名空间下，有可验证阅读窗口的作品。对应所观测的 \(R_{read}\)，同篇多次阅读只计一次。 |
| `adopted_works` | 从结构化最终报告 `conclusions[].highly_relevant_works` 提取的已采纳作品。报告文字称“Reviewer 采纳”，实际统计字段属于报告采纳边界 \(R_{report}\)。原生 Reviewer 采纳另有 `native_reviewer_adopted_works`。 |
| `verified_works` | 独立复核确认、满足时间条件的受支持作品。与工作流 Validator 接受卡片的 \(R_{valid}\) 有不同定义；六次运行中这三对的该字段都存在缺失侧。 |
| Provider 结果 | 单次已有排序回执使用版本无关 arXiv 作品身份汇总。逻辑回执有单式上限 8，原始 HTTP 全页未归档。报告的三个低值来自候选集合。 |

Validator 接受卡片仍可从各运行 `evidence-cards.json` 检查。以上集合的定义各自独立，读过、成卡或最终采用的关系要由记录核对。

## 缺失、失败和配对

对已观测的两组，逐对计算 \(J(A,B)=|A\cap B|/|A\cup B|\)。一边缺失时为 `unavailable`，分子、分母及 Jaccard 均留空。两边已观测且均为空时为 `both_observed_empty`，分母为 0 且 Jaccard 留空。一边已观测为空、另一边非空时 Jaccard 为 0。逻辑检索失败无可比排名，成功且确有空回执可保留空集。未执行查询不补造排名。两个运行是否都完成、策略和额度是否一致是独立字段，部分／失败配对有资料时也可保留描述性统计。`stability.py:53–74,77–100,280–385`。

历史统计覆盖 5 个样例 × 3 个名义配对。P1 首跑用 A，不能与 P2 FB4 混作同条件重复。技术补跑单列。P2 第 2／3 次配对另有 S16 和 S06，它们未同时完成；S16 有局部候选统计 \(6/57\)，S06 候选集合缺失。三组被引用的低值都来自完成配对。现有样本与成功条件限制了外推范围。

## 原样复算

在 `de85447f` 上使用 `scripts/cross_domain/stability.py`，把 [资产清单](asset-inventory.json) 登记的 `evidence-runs.private.jsonl` 和 `stability-judgments.jsonl` 分别传给 `--runs` 和 `--judgments`，将标准输出保存到独立位置或直接校验。全量 `stability.json` 逐字节一致，SHA-256 为 `2657a2558d3a806236670fab2368f02a56c27b83791dc11d2c63b19949e9947c`。另从六个私有运行目录用同版 `evidence_audit.audit` 重建三类作品集合，逐运行哈希集合和逐对统计均一致。复算明细见 [CSV](jaccard-reproduction.csv)。这三对已确认的九条统计均与历史全精度相等，未发现会改变本次数字的身份归一化错误。`verified_works` 的缺失以原归档字段保存在 [实验身份](experiment-identity.json)。
