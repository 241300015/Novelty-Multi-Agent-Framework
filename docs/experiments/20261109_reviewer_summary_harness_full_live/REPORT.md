# 点级 Harness v3：样例论文完整真实工作流

**工作流完成；本次实际覆盖的采用路径通过机械核查，科学评判未通过。**

使用样例论文 MF2033k6lC《面向大规模动态图的图神经网络优化机制研究》，从已有 PaperInput
重新执行提取、规划、公共检索、校验、单卡评审、点级汇总、补检、总结和报告生成。
材料不是合成数据，也不是单独回放旧 Reviewer 输出。复用已有论文解析结果和复制后的
subject-reference bootstrap 缓存；本次没有重新解析 PDF。

## 产物与运行配置

- [简洁版查新报告](../../../outputs/reviewer-summary-harness-live-20261109/runs/0001/MF2033k6lC/report/MF2033k6lC-concise.md)
- [默认版查新报告](../../../outputs/reviewer-summary-harness-live-20261109/runs/0001/MF2033k6lC/report/MF2033k6lC-report.md)
- [结构化审计结果](results.json)
- [运行清单](../../../outputs/reviewer-summary-harness-live-20261109/runs/0001/run.json)

运行时间：2026-11-09 **16:03:10—16:09:24（北京时间）**，373.74 秒，约 6 分 14 秒。
Run ID：`run-ff2e883cc13b4de4ae4bb56dab00a9da`。
代码为 HEAD `0911b5f591b6fbb657d9cb3440f6633b98d14761` 加当前未提交的点级 Harness v3 改动。
运行前记录了 204 个后端源码、提示及配置文件的哈希；运行结束检查均未变化。
旧输入目录四个文件的哈希也均未变化，未覆盖旧实验。

唯一模型为本地 `qwen2.5-7b-instruct`，地址 `http://127.0.0.1:8000/v1`，上下文上限 32,768。
注册表没有付费模型 fallback。两轮、4 路并发、最多 210 次模型调用，每阶段/任务最多 48 次物理来源请求。
公共检索与元数据查询沿用用户既有授权。预检通过，仍提示部分模型没有精确输入 token 准入。

## 执行结果

| 项目 | 结果 |
| --- | --- |
| 工作流阶段 | 29 个阶段均执行成功；节点成功不表示所有内部调用或科学判断成功 |
| 模型调用 | 75 次，74 次成功、1 次 HTTP 400；全部为本地模型，付费调用 0 |
| 已记录 token 用量 | 输入 476,018，输出 7,125，合计 483,143；失败调用没有用量回执 |
| 物理来源请求日志 | 23 次，均为 HTTP 200；不代表元数据身份验证全部通过 |
| 单卡评审 | 同一张 NP-1 Survey 卡评审两次，两次均完成 |
| Reviewer Reader | 2 次成功，均读取同一份 1,403 字符摘要，没有读参考论文全文 |
| 点级汇总 | NP-1 两次，每次“采用菜单 + 结论草稿”两次模型调用，均完成 |
| 定向复核 / 放弃 / 格式修复 | 均未发生，不能宣称这些真实路径已验收 |
| 最终报告文献 | 1 篇，展示为文献[1] |

Reviewer 的 12 次实际模型请求由 8 次菜单（单卡 6、点级 2）、2 次单卡最终草稿、2 次点级结论组成。
严格 schema 递归检查、实际响应字段和枚举、原文范围与哈希、Reader 回执、Card/Work 证据关联、
点级复制及报告权威字段绑定均无机械审计错误。这是本地兼容后端的实测，未调用真实 OpenAI 后端。

## 点级协议确实改变了什么

| 实际调用 | 阶段 | 模型输出 |
| --- | --- | --- |
| 0057 / 0073 | `select_judgments` | 只有 `option_id`，选择采用剩余单卡判断 |
| 0058 / 0074 | `draft` | 只有 status、verdict、verdict_reason、confidence、supplement_request |

最终模型输出没有比较列表、文献列表、证据 ID、继承列表或修改列表。
Harness 复制每轮已采用单卡的全部三项比较及相关文献条目，理由和证据关联与对应单卡记录完全一致。
这与上一轮“模型重新填写比较、内容恰好相同而被标成 inherited”有明确区别。

两轮默认单卡交接分别为 1,962 和 2,170 字符，不含原文、阅读账本或真实身份字段。
这是 `len(json.dumps(card_reviews, ensure_ascii=False))`，不是完整请求 token 数。
两轮菜单/结论输入分别为 2,387 / 2,661 和 2,508 / 2,778 tokens。
新协议正常采用需要两次调用；本次任务流和有效文献数量与上次不同，不能用总耗时比较证明性能改进。

## 仍存在的科学评判问题

两次单卡评审读取的都是 Survey 的同一份摘要。摘要介绍图总结及 GNN 方法的综述范围，
包括图自编码器等方法类别，没有给出与目标三项技术特征相互排斥的直接证据。
但单卡 Reviewer 把三项特征都判为 `contradicted`，理由分别是参考材料没有具体介绍某个机制、
没有详细描述学习过程、没有提到重构误差训练的具体方法。

**摘要没有详述，不足以证明技术特征不符。** 点级模型两轮都直接选择采用，没有触发复核或放弃。
首轮输出 `novel`，第二轮输出 `partially_novel`；最终理由仍以这些未详述的内容支撑部分新颖性。
因此不能接受本报告的科学裁定。程序没有改写单卡比较，但忠实复制也会保留单卡错误。
不能把这次问题描述成 Harness 把 unknown 字段自动升级；本例单卡输出本身就是 contradicted。

Coordinator 和 Renderer 保留了 Reviewer 的权威字段，没有另行改变裁定。
简洁报告的整体总结和逐点逐篇两层均存在，但其中“与该特征不符”等表述来自上述未被纠正的单卡判断。
报告原件保留实际输出，未人工修改为正确结论。

## Researcher 上下文超限与未覆盖的点

调用 `0052_local-qwen2.5-7b.json` 属于 **NP-2 Researcher**，不是点级 Reviewer：

```text
30039 input tokens + 4096 completion reservation = 34135 > 32768
HTTP 400 / ModelClientError
```

该任务已留下 13 次读取记录，但未生成 EvidenceCard，结果为 partial。
后续没有可供 NP-2 单卡评审和点级汇总使用的卡片；最终报告显示
`insufficient_evidence / material_unavailable`，技术失败仍保留在结构化执行账本中。
不能把这概括成“NP-2 没有相关研究”或“NP-2 Reviewer 超限”。本轮没有修改上下文管理。

NP-3 首轮和补检也未生成有效卡片，最终同样为材料不足。
因此这次真实汇总只覆盖一张 NP-1 卡的采用路径，未覆盖 NP-2 汇总、多卡取舍、定向复核、
放弃单卡、全部放弃或格式修复。这些路径已有的离线测试不能算作本次真实验收证据。

报告执行账本另有 metadata.no_match 2 条、metadata.identity_mismatch 8 条、
model.request.http_rejected 1 条、evidence.missing 4 条、coverage.no_match 2 条；条目数不是独立 HTTP 请求数。
查新点提取本身的范围状态仍为 pending_coverage，不代表整篇论文的贡献已穷尽。
本例文献[1]关联正常，不能外推为全局编号关联缺口已修复。

## 复现与边界

标准入口仅绑定一个本地模型注册表，实际启动命令：

```bash
LOCAL_VLLM_API_KEY=EMPTY timeout 1800 \
  /home/lya3106643285/miniconda3/envs/Novelty/bin/python \
  outputs/reviewer-summary-harness-live-20261109/run.py \
  --paper-json outputs/reviewer-summary-harness-live-20261109/input/MF2033k6lC/paper-input/others/paper.json \
  --runs-root outputs/reviewer-summary-harness-live-20261109/runs --run-number 1 \
  --profile outputs/reviewer-summary-harness-live-20261109/profile.json --isolated-config \
  --max-rounds 2 --max-concurrency 4 --max-model-calls 210 --max-physical-provider-requests 48
```

复现时须换新目录或运行编号，不能覆盖本次产物。原始请求、工具回执和报告在本地 ignored outputs 中；
本目录保存摘要和哈希。实验目录的 `audit.py`、`audit_contracts.py`、`audit_point_harness.py`
只读取实际产物并生成核查记录，不调用模型。

本次只运行真实实验并记录结果，没有继续修改生产实现、提交、推送或部署。
此前 401 项离线通过不计为本次真实验证；最初误解请求所做的测试收集也不计入实验。
“unknown 升级为最终裁定”和“文献编号关联丢失”仍需独立验收。
