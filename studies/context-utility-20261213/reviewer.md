# Reviewer 的上下文传递与缓存

2026-12-13，审计本地 main 提交 `a5bdc71ae`。本次运行了三个离线样例，未请求模型、未改生产代码。下文代码路径以 `backend/src/novelty_agent_framework/` 为起点。

## 一段引文何时能被汇总模型看到

**单卡评审能看到原文，汇总阶段先看到判断和已选证据的代号。即便一段证据已入选，也未必能在汇总时调出原文。** 这在当前实现中可复现。影响结论的程度仍需另测。

| 位置 | 实际传递的内容 | 可见性边界 |
|---|---|---|
| 单卡入口 `agents/reviewer_card.py:129–145` | 创新点、任务、当前卡、证据账本允许的材料、特征表 | 只包含这张卡所需的材料 |
| 单卡继续阅读 `workflows/reviewer_reading_policy.py:146–151,173–181` | 新读取的准确引文、材料角色和范围、可用证据与决策菜单 | 可区分局部阅读和全文 |
| 单卡结果 `core/reviewer_judgments.py:151–191` | 材料整体判断和特征比较都能选证据，论文级证据集合取两者并集 | 两者的集合可以不同 |
| 点级汇总 `agents/evidence_reviewer.py:473–485,1131–1179` 与 `core/reviewer_summary.py:16–42` | 创新点、特征表、单卡判断及理由、补查需求、限制、入选证据代号。会校验代号还原后与交接记录相符 | 不默认发送单卡阅读日志、全部引文、原始任务列表。日志留存不等于本轮可读 |
| 回查 `workflows/reviewer_summary_policy.py:73–103` 与 `core/reviewer_summary.py:61–87` | 菜单按特征比较中的引用成组构造，返回完整引文及哈希 | 只在已留存的证据中回查。超出剩余字符预算时整组不展示。默认上限为两次、合计 32,000 字符，见 `config/agents/reviewer.example.json` |

### 可复验的离线对照

以 `tests/test_reviewer_summary_handoff.py:16–42` 的 `sample()` 为基础，7 段证据每段 8,000 字符，3 个特征各引用两段。保持原文和预算固定，仅改变第七段 `rev_ev_6` 的引用归属。每次重新经过正式交接校验和汇总菜单生成。以下数据为菜单初始状态，未发生实际回查。

| 第七段的归属 | 已读段数 | 入选段数 | 汇总首轮含原文 | 菜单能回查的段数 | 第七段能调出 |
|---|---:|---:|---|---:|---|
| 已读、未选 | 7 | 6 | 否 | 6 | 否 |
| 只挂在论文整体判断 | 7 | 7 | 否 | 6 | 否 |
| 同时挂在第一项特征比较 | 7 | 7 | 否 | 7 | 是 |

第三组若先回查第一项，使用 24,000 字符，剩余 8,000 字符无法再容纳另两组中的任何一组。这是根据组长与预算推算的上限。回查菜单的可达范围与一次运行能实际看到的范围不同。

可在仓库根目录的 Novelty 环境用 `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=backend/src:.:tests python` 执行以下代码。无需网络或密钥。

```python
from test_reviewer_summary_handoff import sample
from novelty_agent_framework.agents.evidence_reviewer import _compact_summary_rows,_summary_model_rows
from novelty_agent_framework.core.reviewer_choices import SummaryChoices
from novelty_agent_framework.core.reviewer_summary import SummaryVerification
from novelty_agent_framework.workflows.reviewer_summary_policy import ReviewerSummaryPolicy
for mode in [0,1,2]:
 req,rows,_=sample()
 r=rows[0]['review']
 if mode:r['highly_relevant_works'][0]['evidence_ids'].append('rev_ev_6')
 if mode==2:r['feature_comparisons'][0]['evidence_refs'].append('rev_ev_6')
 compact,ids=_compact_summary_rows(req,rows)
 c=SummaryChoices(_summary_model_rows(compact))
 v=SummaryVerification(req,compact,max_chars=32000,max_requests=2)
 p=ReviewerSummaryPolicy(req,c,v)
 targets=[t.evidence_ids for kind,t,_ in p.actions.values() if kind=='recheck']
 print(mode,len(r['review_evidence']),len(ids),'SOURCE_' in str(c.model_handoffs()),targets)
```

## 缓存变化能说明什么

历史提交 `c82f545d8` 将每轮变化的预算、Reader 状态等从首条系统消息移动到临时尾部。现行逻辑见 `core/tool_call_harness.py:380–448`。提交 `764bac55c` 在 Luna 适配层为稳定历史设置显式缓存断点，见仓库根目录 `backend/env/luna_chat.py`。前者直接解释了早期前缀不稳定的实现原因，后者还受服务端缓存策略影响。它们都没有证明模型能在跨阶段恢复某条证据。

| 历史证据 | 缓存输入 / 总输入 | 比例 |
|---|---:|---:|
| run-8f366503 | 2,884 / 3,500,610 | 0.082% |
| run-7b3310fc | 5,768 / 5,945,019 | 0.097% |
| run-bc8ccb20 | 4,326 / 8,624,789 | 0.050% |
| 12 月 7 日 MF2033k6lC 完整流程，提交 2276e1eb6 | 775,110 / 1,497,993 | 51.74% |

前三行来自本地历史任务书 `D:/data/download/codex_task_spec.md:11–18`，其中另一实验分支记录为 73%–76%。最后一行来自该次历史验收摘要，运行任务 ID 为 `75d0f63666f946f2ac43eb7625e39fb4`。本次未在项目工作树中找回该次逐调用原始账本。表中均为全流程口径，不同样本、分支和组合改动无法分离单项因果，也无法确认 Reviewer 单阶段的前后百分比。当前两篇 4B/9B 实验没有进入 Reviewer。

## 建议下一组效用实验

先固定单卡判断和引文，把能改变结论的限定条件分别放入仅材料级引用、特征级引用和从未入选的已读证据。比较现行汇总与新增材料级回查选项，保持采纳规则、来源校验、阅读预算和模型一致。记录限定条件能否回查、是否实际回查、最终判断是否保留限制、错误采纳率、延时和输入用量。另设无关引文对照，监测冗余阅读。若命中缓存增加而限定条件保留率下降，应分别报告。现有样例证明了菜单边界，不能据此决定扩大所有上下文。
