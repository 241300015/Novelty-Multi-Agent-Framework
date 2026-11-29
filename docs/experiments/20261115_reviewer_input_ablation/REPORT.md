# 剔除 Researcher 判断：真实单卡配对实验

**输入边界已收紧；本例部分特征判断更保守，但目标论文复述和证据误判仍存在，不能作为科学评判通过。**

## 修改范围

在 `review_controlled_card()` 组装模型初始输入时，使用 `reviewer_card_model_view()` 对副本做白名单投影：

- Card 保留身份、任务/查新点关联、标题、来源和证据关联；移除 `main_contribution`、`overlaps`、
  `differences`、`cited_by_paper`、`possible_baseline`、`relevance`、`confidence`。
- Evidence 保留身份、Work/Artifact、任务/查新点关联、`quote`；移除 `interpretation`、`confidence`。
- 查新点、技术特征、任务、原文、提示词、输出 schema、菜单、预算及引用校验保持原样。

原始领域数据完整保留。证据 ID 仍由 Harness 映射和解析；Reader 仍使用完整请求进行授权。
这次没有改变 Researcher 生成、旧 `review()` 兼容路径、点级权威裁定、Coordinator 或 Renderer。
没有同时增加 `contradicted + insufficient` 拒绝规则，以免把其他修复混入这次输入对照。

## 实验设计与可追溯性

- 日期：2026-11-15；基线提交 `05828f08` 加本次输入投影改动。
- 材料来自 MF2033k6lC 的 2026-11-09 完整真实工作流：NP-1 同一张 Survey 卡，
  《A Comprehensive Survey on Graph Summarization with Graph Neural Networks》。不是合成材料。
- 从冻结的 checkpoint 重新启动六次完整单卡流程：初评、阅读决策、真实 Reader 回读、重评、最终说明。
  这次没有重新执行检索、点级汇总、Coordinator、Renderer，也没有生成新的整篇查新报告。
- A 组在实验脚本中临时绕过新增投影，恢复旧输入；B 组使用新生产路径。配对顺序为 A/B、B/A、A/B。
  每组独立加载相同配置、复制同一份材料，使用独立状态和账本。同一配对固定相同短选项编号。
- 本地 `qwen2.5-7b-instruct`，`http://127.0.0.1:8000/v1`，temperature=0，max_tokens=8192。
  模型标识相同不代表已独立核验模型权重版本；没有设置服务端随机种子。
- 六次均实际读取同一个摘要 Artifact，范围 `[0, 1403)`，原文与哈希完全一致。
  Reader 选择未被强制；相同读取是实际运行结果。
- 三组实际首次请求的差异均仅为上述字段删除；系统提示、初始菜单及参数相同。
  每对四次调用的模型参数、schema 均相同；剔除组后续调用也保持清理后的初始输入。
  初始用户 JSON 从 3,779 字符降至 2,948 字符，不是完整请求 token 数。
- 完成的六次试验共 24 次模型调用，全部成功；输入 70,908 tokens、输出 4,205 tokens。
  六次单卡调用累计约 136 秒，不含准备与核查。付费 API 调用为 0，没有新增公共检索。

最初尝试完成一次基线后，因跨输出目录复用已绑定启动快照的配置对象，在第二次试验启动前被保护机制拒绝。
修正脚本为每次加载独立配置后，在新目录完整重跑。旧尝试保留且不纳入配对统计；它另有 4 次成功本地调用。
本轮实际总计 28 次本地调用，正式配对分析使用其中 24 次。

原始请求、响应、读取回执、结果和源码哈希在
[`outputs/reviewer-input-ablation-20261115-r2`](../../../outputs/reviewer-input-ablation-20261115-r2)。
该目录属于本地忽略的运行产物；可提交的[结构化结果](results.json)保留六次理由、比较、人工核查、输入与产物哈希。
原始失败尝试为 `outputs/reviewer-input-ablation-20261115`。生产代码和源材料运行前后哈希未变化。

## 逐次结果

F1：引入图摘要技术将原图映射到固定规模的新图；F2：通过图自编码器学习节点表征；
F3：利用重构误差训练节点表征。

| 配对 | 输入 | F1 | F2 | F3 | 人工核查：仍复述目标论文 |
| --- | --- | --- | --- | --- | --- |
| 1 | A 原输入 | contradicted | contradicted | contradicted | 是 |
| 1 | B 剔除 | supported | unknown | unknown | 是 |
| 2 | A 原输入 | supported | unknown | unknown | 是 |
| 2 | B 剔除 | supported | unknown | unknown | 是 |
| 3 | A 原输入 | supported | supported | supported | 是 |
| 3 | B 剔除 | supported | unknown | unknown | 是 |

所有调用均达到 `status=reviewed`，支撑菜单均选择 `usable`，只能说明流程完成。
按当前实际提供的摘要核查，六次均未通过科学评判：摘要没有直接支持 F1 的“固定规模映射”，
也没有提供能够证明上述特征不符的互斥描述。

A 组配对 1 把“没有具体介绍”写成 `contradicted + insufficient`，并称“因此，该工作在这些方面具有创新性”。
A 组配对 3 则直接声称文献中提到了 GSAERU 及其技术细节，而读到的摘要没有这些内容。
它们都通过了现有引用校验，说明身份合法并不意味着原文支持判断。

B 组三次均把 F2/F3 保留为 `unknown + insufficient`，比 A 组配对 1/3 更符合当前材料限制。
但 F1 三次仍为 `supported + direct_statement`，并标成 `author_method`。
它引用的只是“过去多数图总结技术尝试统计地捕获图的重要部分”，不足以证明具体的固定规模映射机制，
也不能把综述介绍的既有方法当作综述作者提出的方法。

## 复述问题：不能用字符串前缀冒充语义改善

A 组配对 1 的说明开头：

> 该工作提出了一种基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络模型无法处理动态图的问题。

B 组配对 1 的说明开头：

> 该研究提出了一种基于图摘要技术的图表示学习模型GSAERU，解决了现有图神经网络模型无法处理动态图的问题。

B 组仍以“这表明该研究确实引入了新的方法来处理动态图”收尾，混淆目标论点与参考材料支持。
配对 2/3 的 B 组则省略“该研究”，直接以“提出了基于图摘要技术的图表示学习模型GSAERU”开头。

脚本中的 `target_claim_prefix_in_support_reason` 只检查精确的“该工作 + claim”：A 为 3/3，B 为 0/3。
**这只是字面前缀指标；人工核查的目标论文复述两组均为 3/3。** 因此不能报告“复述已消失”。

## 验证与限制

- 输入边界、受控阅读、严格 schema、选项协议：60 项通过，见 [boundary-tests.log](boundary-tests.log)。
- 点级汇总 policy、handoff、workflow Reviewer：42 项通过，见 [workflow-tests.log](workflow-tests.log)。
- 三对实际请求差异审计、材料一致性、原请求不变、生产源码不变均通过；`git diff --check` 通过。
- 未运行本轮全量仓库测试，未调用真实 OpenAI 后端，未重跑完整论文工作流。
- 这是一个真实材料案例的三次配对，不是三篇独立论文。A 组本身有输出波动，不能泛化效果或声称统计显著。
  移除多个字段属于整体消融，不能归因到某一个字段；缩短输入也是这项干预的一部分。
- B 组保留的原文仍由上游选择；本次不是“消除全部 Researcher 影响”，也未独立重审原始查新点提取。

当前保留输入隔离修复。下一步需要单独处理目标论文与参考文献归属、具体特征的证据蕴含，以及
最终说明与特征关系的一致性。没有宣称解决 unknown 升级或文献编号关联问题。
仅重渲染旧数据不会修正旧判断；若要更新查新报告，需要重新单卡评审、点级汇总及报告生成。
