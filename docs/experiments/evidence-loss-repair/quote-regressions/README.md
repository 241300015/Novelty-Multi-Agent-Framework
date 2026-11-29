# 引文构建与旧 Reviewer 中断回归

## DistDGL 的第二次重复

在 `dsgnn-FB4-715efbddda52-r2` 中，arXiv `2010.05337v1` 的原始正文句子以 “It follows” 开头。模型初稿和纠正稿都把句首改成 “DistDGL follows”。句中另有两个换行，生产 Builder 的既有空白归一化可以处理。四份实际 Reader 回执均通过作品、制品、SHA-256 和原文切片核对。问题句位于正文读回执的字符区间 `[11924, 12140)`，属于当时实际读过的范围。

用正式 `EvidenceCardBuilder` 编译原始初稿及纠正稿，目标卡两次均因 `builder.quote.unmatched` 被拒。原初稿的另一张卡照常构建。该 DistDGL 草稿中的其他引用可以绑定，说明一个失配会阻断整张待构建卡。把控制组输入设置为真实句子，或只折叠其换行，均能绑定到同一作品、制品、读回执及原文坐标。只提供该句之前的 Reader 切片时，同一句再次被拒。控制组仅用于判断根因，没有改变历史草稿、证据卡或预算。

这是把原文主语替换进引句的生成错误，保留逐字绑定规则。相同论文第一次重复的年份校验失败由身份回归另行核对。[逐项回归及材料哈希](distdgl.json)

## Sketch-DBH 的两个旧中断

| 运行 | 中断位置 | 已用调用、读量 | 原运行中剩余 | 处理 |
| --- | --- | --- | --- | --- |
| FB4 K8 r1，2212.05009 | Reviewer 单卡 `harness.budget_exhausted` | 14/14 次，88,000 字符 | 8,000 字符、1 次工具额度和 0 次模型调用 | 保留预算截断 |
| FB4 K16 r2，1902.01543 | Reviewer 单卡 `model.transport` | 7/14 次，40,000 字符 | 56,000 字符、7 次工具额度 | 保留技术未完成及此前证据 |

K16 r2 失败请求已派发，精确请求档案通过哈希核对。没有响应及用量，历史估价保持未知，原预留为 ¥0.0823788。两个运行都保存了正式汇总 checkpoint，并将未完成的单卡作为冻结结果纳入其中。现有恢复入口只能用这组单卡结果重试汇总；它无法恢复单卡当时的可变读取进度、选择绑定和剩余预算。K16 的失败码允许在具备单卡 checkpoint 时补一次，但这份档案只有汇总 checkpoint，因此本轮没有派发恢复调用。[预算、回执与 checkpoint 摘要](reviewer-recovery.json)

## WSL 离线复现

在本轮独立工作树根目录，使用项目的 Python 环境运行。默认从同级 `retrieval-return-count` 工作树读取上轮私有档案；可以用 `--archive-root` 指定持久保存的同等副本。公开轨迹按上一轮提交和物理运行 ID 提供报告、位置信息和哈希。精确编译还需要未脱敏的草稿、读回执和 SourceStore，可依据记录中的哈希与本地保留内容核对。

```bash
python scripts/evidence_loss/quote_replay.py
PYTHONPATH=.:backend/src python -m pytest -q tests/test_evidence_card_builder.py
```

两项历史失败和两个旧运行状态均已离线复现，16 项既有 Builder 测试通过。
