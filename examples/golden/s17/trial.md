# S17 试评记录

**一句话结论**　两次历史运行均保留了核心技术方向，候选漂移仍然很大。固定语料和预算后，单个短语就能替换大部分候选，同时保留同一篇对照论文。因此，候选重合度与关键文献命中要分别看。以下三项观察不可混算。

## 1　原始 Luna 运行

读 [R2 完整报告](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/f75e7eb32c95d7c4fded273a514f1f18e62e289b/docs/experiments/cross-domain-generalization/query-reports/S17-MG19333vrw/p2-s17-r2-01/full.md) 与 [R3 完整报告](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/f75e7eb32c95d7c4fded273a514f1f18e62e289b/docs/experiments/cross-domain-generalization/query-reports/S17-MG19333vrw/p2-s17-r3-01/full.md) 的第三节、5.3 和 6.4。

- 两次均识别相关小节逐 token、其余只读总结，以及用重复结构统计确定细读范围。两次查新点摘要都未明确按间隔在语料上聚合并预选偏移，不能认定已经完整还原 NP-2，也没有明确写成动态选择。R3 另将总结 token 的插入并入位置表示点。故本轮只确认方向一致。
- NP-1 第一条实际检索式中，R2 约束音乐生成和高效注意力，R3 改成混合注意力与分段摘要，领域限定消失。两条都零命中。R3 的另一条局部注意力与全局 token 路线有命中。保留跨领域搜索有价值，但需要独立保留领域内路线。
- [稳定性归档](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/233ec97fffe8bae4c313d3ee88ab2290d101c1d2/docs/experiments/cross-domain-generalization/stability.json)中实际派发查询文本交集 0/34，候选交集 4/43（25 和 22 篇），采纳交集 2/31（16 和 17 篇）。按 [evidence-claims.jsonl](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/233ec97fffe8bae4c313d3ee88ab2290d101c1d2/docs/experiments/cross-domain-generalization/evidence-claims.jsonl) 中 adopted 的 work_id 回算，两边采纳集各命中 0/6。两篇共同采纳的工作 [2211.08141](https://arxiv.org/abs/2211.08141) 和 [2309.02243](https://arxiv.org/abs/2309.02243) 的 arXiv 编号月份均晚于截止日，不能按本口径充当前置证据。历史任务未设本次截止日。
- 未恢复 25 和 22 篇候选的完整 ID，**历史候选召回率未知**。采纳 0/6 不能倒推检索 0/6。历史运行包含额外查新点、补查和执行失败，不能把总差异归因给一个模块。

## 2　固定语料的受控试验

用本地 Kaggle arXiv v315 共 3,283,256 条元数据。每组只取两个主查新点，每点三条宽式，每式最多 8 篇，合并按 arXiv ID 去重。历史式取完整报告 5.3 每点前 3 条双组式。组内 OR、组间 AND，题名或摘要内连续英文词匹配，标点和大小写归一。按 v1 日期降序、同日 ID 升序。v1 缺失或日期无法解析则跳过。数据含后续修订，不能还原历史题录。未调用生产检索工具，未模拟 arXiv all 字段、实时排序、三组收窄、补查或网络故障。

| 六条宽式 | 各式截断前命中 | 去重候选 | 六篇对照内命中 |
|---|---|---:|---|
| R2 | 0 / 0 / 6 / 0 / 1 / 0 | 7 | 1 · MELONS |
| R3 | 0 / 1 / 8 / 0 / 2 / 4 | 15 | 1 · MELONS |
| R2 只改一个短语 | 0 / 0 / 4 / 0 / 1 / 0 | 5 | 1 · MELONS |
| 参考策略 | 20 / 13 / 27 / 5 / 26 / 9 | 42 | 4 · Long-Short、MELONS、Theme、重复统计研究 |

R2 和 R3 的重合为 2/20。只改 R2 第三式的第二组，把 musical structure 换成 long-term structure（R3 第六式），保留 long-range dependency 等其他词。该式从 6 篇变为 4 篇，仅 MELONS 重合，Jaccard 为 1/9。全部六式合并从 7 篇变为 5 篇，交集另含 1806.08236，Jaccard 为 2/10。一个短语足以改变外围结果，本例中也确实保住了唯一命中的对照篇。仅命中 1/6，不能据此称核心质量足够。

## 3　排除多读论文的优势

同样的检索次数仍可能产生更多候选。再按六条路线轮流各取一篇，去重后截到相同的总阅读篇数。遍历 6! 种固定轮询顺序，检查是否依赖路线顺序。720 种顺序共享同一批结果，不能当成 720 次模型实验。

| 阅读上限 | R2 | R3 | 参考策略 |
|---|---|---|---|
| 5 篇 | 恒为 1 | 恒为 1 | 120 种为 0，600 种为 1 |
| 7 篇 | 恒为 1 | 恒为 1 | 480 种为 1，240 种为 2 |
| 15 篇 | 候选不足 | 恒为 1 | 恒为 3 |

在小预算下，参考策略可能输给历史式。它是有待优化的示例，不能作为要求模型复刻的答案。仍未命中 Music Transformer 与 Combiner。对照篇已知后才构造了路线，存在针对本题选词的偏差。下一次可固定六式，单独比较新近优先与相关性排序，观察较早工作是否恢复。评测新模型时保留每次全部候选 ID 与派发式，单列失败、空集、单次命中、反复命中的对照 ID 和全候选 Jaccard。双方皆空的 Jaccard 记缺失。

## 复查

在仓库根目录运行。第一条只读已存结果，第二条需要本地快照和脚本中指定的两个 Git 提交。脚本只读取档案和数据，完整重跑可输出到临时文件再比较。

```bash
python3 examples/golden/s17/check.py
python3 examples/golden/s17/replay.py ~/download/novelty/arxiv/metadata/kaggle-arxiv-v315.jsonl > /tmp/s17-check.json
diff -u examples/golden/s17/replay.json /tmp/s17-check.json
```

[逐式结果、文献 ID 和语料 SHA-256](replay.json) · [试题与判据](README.md) · [结构化答案](case.json)
