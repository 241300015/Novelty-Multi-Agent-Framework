# 历史前作标签与本批样例的对应关系

**本批 17 个目标没有可直接复用的、按查新点预先标注的核心前作集合。** 因此正式结果中，“已知核心前作命中”和“已知前作召回率”均为无法评价。S16 的两项机制另有可追溯的历史候选标签，适合在查新点语义对齐后做限定范围的探索性比较。

## Planner Benchmark 的目标

在本地提交 `5b27ab7b20819d459b0e36fdefc3b07f5eeb2254` 的 `fixtures/experiments/planner_benchmark/` 中，`dev/cases.json` 和 `dev/judgments.json` 对应 ViT 和 LoRA，`holdout/cases.json` 和 `holdout/judgments.json` 对应一项地震检测方法。每题有一篇核心前作、两篇部分相关前作。本次按目标论文身份核对了 17 份 PDF；三道题均无同一目标。样例中同样使用视觉注意力、Transformer 或图学习，只能建立领域联系。

## S16 可对齐的历史证据

S16 的 `examples/paper-samples/MF2033k6lC.pdf` 与旧实验的 `examples/MF2033k6lC.pdf` 指向同一 Git blob `0da47c7bf94b6bab1e444ca2c0c22e0caaa95985`。可以在正式基线 `625100e9824de16f8d30e14767e8a62fe84196b4` 和下表的数量消融提交中分别检验。旧实验留存的 `docs/experiments/20260915_184612/input/MF2033k6lC/paper-input/others/paper.json` 正文中同时出现 Sketch-DBH、DSGNN 和 SimHash。

| 本地证据及位置 | 标签适用对象 |
| --- | --- |
| 数量消融 `b1adb3197e8b86e81ab773a20d2124b503e982ae`，`docs/experiments/planner-group-ablation/inputs/fixed.json` | 两次不同历史启动各自的 NP-2。Sketch-DBH 依据流式节点度数放置边并跟踪高频节点；DSGNN 对分布式 GNN 使用草图小批量训练并聚合损失。 |
| 同一提交及目录中的 `inputs/judgments.json`、`inputs/subject-bibliography.json` | 前者仅存 ViT、LoRA 的 Benchmark 标注；后者有 S16 全文级 91 条参考文献，缺少逐查新点相关性分级。 |
| 七策略实验 `7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6`，`docs/experiments/planner-query-execution-strategies/ratings.json` | 助手依据标题、摘要对历史检索候选池分级。Sketch-DBH 有 80 条，9 条直接可比、47 条部件相关；DSGNN 有 85 条，6 条直接可比、42 条部件相关。 |
| 迭代引文实验 `3461b17687d9fc4cb49ef7241456da2bd12ad730`，`docs/experiments/iterative-retrieval/citation/seeds-input.json` | 为引文追溯从历史检索结果中预先选定的受控种子，其 arXiv 首版材料在该实验中做过版本核查。 |

四个受控种子可用于复核**相同机制**的历史候选重现情况。它们来自一次既有检索策略，抽样受当时的候选范围和排序影响。

| S16 查新点 | 历史分级为直接可比 | 历史分级为部件相关 |
| --- | --- | --- |
| Sketch-DBH | arXiv 1902.01543 | arXiv 2204.00650 |
| DSGNN | arXiv 2010.05337 | arXiv 2009.10273 |

## 比较边界

本次每次都从 PDF 重新提取查新点。历史两份输入虽然都叫 NP-2，但来自不同启动，不能按序号和当前结果配对。若开展探索性复核，应先以查新点原文和技术特征确认同一机制，再按规范化 work ID 分别核对“检索命中、实际阅读、最终采用”；未分类的新论文保留未知。论文级输出若无法还原到同一机制，仅能报告论文级重叠。

历史消融使用的检索末日为 **2023-04-07**。本轮独立身份表 `evaluator-target-identities.json` 中 S16 的 `target_publication_date` 为空；历史日期仅可用于单独标出的敏感性对照。历史页面可能展示后续修订摘要，例如 DSGNN 的历史直接可比候选 2207.03522、2303.13775。要判断截止日前能否支持某个技术特征，需核对当时已公开的具体版本。历史标签核查没有改变本轮输入、评分口径或任何运行的标签。

固定提交中的数据可用 `git show <提交>:<上表路径>` 读取。
