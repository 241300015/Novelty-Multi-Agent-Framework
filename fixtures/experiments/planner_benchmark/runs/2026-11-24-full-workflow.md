# Luna 独立路线 v2 完整工作流试跑

使用 main 工作树的环境配置和标准 `PaperInput` 入口，对两道开发题各执行一次成功的完整工作流。输入标题取开发题编号，正文只含公开题面的查新点，参考文献为空。提取器、Planner、Researcher、Validator、Reviewer 和报告生成均由标准工作流调度。

两次成功运行的配置快照均为 `independent_routes`，路线提示词 v2 的 SHA-256 前缀为 `bab95a47dcee`。限制为一轮英文调研，每个提取出的查新点生成三条路线，每式最多取 8 篇，每个调研任务合并后最多选 8 篇进入阅读。原始网页请求确认，ViT 筛到 2020-10-21，LoRA 筛到 2021-06-16，均按首版提交日过滤、首次公告日期倒序、每页 25 篇。阅读使用通道交付的文献版本。这份记录按完整工作流的任务边界统计。

## 检索

| 题目与提取点 | 三路原始返回数 | 不同候选 | 选入阅读 |
| --- | --- | ---: | ---: |
| ViT NP-1 图像分块与线性映射 | 2 / 1 / 8 | 11 | 8 |
| ViT NP-2 图像块之间的全局自注意力 | 0 / 8 / 0 | 8 | 8 |
| ViT NP-3 整幅图像分类 | 1 / 6 / 1 | 8 | 8 |
| LoRA NP-1 冻结权重并训练低秩增量 | 3 / 0 / 4 | 7 | 7 |

ViT 跨点去重后检索到 25 篇，22 篇进入阅读。LoRA 检索到的 7 篇全部进入阅读。两题各自的已知核心与部分相关文献均未进入原始返回列表。

## ViT 的证据如何进入报告

三个任务共读取 24 次摘要，涉及 22 篇不同论文。Researcher 另读取 2 篇论文的全文片段。共生成 5 张证据卡，Validator 拒绝了 1 张元数据无法核实的卡。其余 4 张送入 Reviewer 并保留到报告，来自两篇不同的论文。Reviewer 实际调用模型 32 次，分别对三个点给出 `insufficient_evidence / semantic_evidence`。

| 提取点 | 原始卡 → 通过校验 | Reviewer 仍缺的证据 |
| --- | --- | --- |
| NP-1 图像分块与映射 | 1 → 1 | 图像块通过线性映射成为 token |
| NP-2 块间自注意力 | 3 → 2 | 自注意力覆盖全部图像块并建模块间关系 |
| NP-3 整图分类 | 1 → 1 | 基于上述表征给出整幅图像的分类输出 |

已知核心 `1911.03584` 未命中。报告保留了已获支持的部分和待核实特征，三个查新点均未给出新颖性判定。标准入口成功退出，耗时约 5 分 26 秒。[ViT 报告](../../../../outputs/planner_benchmark/workflow/20261124T035128490497Z-dev-01/runs/0001/dev-01/report/dev-01-report.md) · [ViT 运行清单](../../../../outputs/planner_benchmark/workflow/20261124T035128490497Z-dev-01/runs/0001/run.json)

## LoRA 接入与结果

第一次调用在提取器的语义复核阶段收到 HTTP 400。Luna 的接口拒绝带顶层 `anyOf` 的结构化输出 schema。修复将这种请求改用 JSON 对象输出，并将包含动态选项的完整 schema 随消息交给模型，原有业务校验继续执行。包括 token 上限和空工具选择在内的格式适配已进入公共模型客户端。

重跑后 Researcher 成功读取 7 篇摘要，未打开全文，生成 0 张证据卡。进入 Reviewer 阶段时没有可审材料，系统直接记录 `insufficient_evidence / material_unavailable`，Reviewer 模型调用为 0。报告记录了缺失证据和一轮调研上限，已知核心 `1803.10082` 未命中。[LoRA 报告](../../../../outputs/planner_benchmark/workflow/20261124T035102564616Z-dev-02/runs/0001/dev-02/report/dev-02-report.md) · [LoRA 运行清单](../../../../outputs/planner_benchmark/workflow/20261124T035102564616Z-dev-02/runs/0001/run.json)
