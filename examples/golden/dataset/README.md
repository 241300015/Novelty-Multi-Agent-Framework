# Golden Example 小型开发集 v0.2.0

本版冻结五篇论文共有的部分，用于校准创新点提取、固定创新点后的检索规划、文献比较和评分者判断。共 5 篇论文、10 个创新点、30 条必要关系、30 条参考路线、20 条摘要比较记录、90 道评分题。版本号独立于单篇案例版本。

**直接使用**　从 [输入目录](v0.2.0/inputs) 选一项给被测端。整套交付物含答案，禁止把整个目录放入被测端上下文。评分者使用[答案目录](v0.2.0/keys)。[版本清单](v0.2.0/manifest.json) 含同研究 ID，仅供管理端使用。

| 输入 | 实验单位与可见内容 | 如何评价 |
|---|---|---|
| [papers.jsonl](v0.2.0/inputs/papers.jsonl) | 按 examples 目录下的相对路径加载五份原始 PDF。路径和样本号由工具端管理 | 对照 [points.jsonl](v0.2.0/keys/points.jsonl) 逐项核验，允许拆分和合并 |
| [planner.jsonl](v0.2.0/inputs/planner.jsonl) | 每点一条英文主张和三项技术特征，供固定起点的规划实验 | 对照逐点检索意图、区分问题和预选 ID。路线无需逐字一致 |
| [reading.jsonl](v0.2.0/inputs/reading.jsonl) | 每点固定文献清单，只有 ID 与题名。由工具端获取对应摘要再送读 | 对照 [reading 答案](v0.2.0/keys/reading.jsonl) 的贡献、交集和证据边界。正文结论需另查正文 |
| [quiz.jsonl](v0.2.0/inputs/quiz.jsonl) | 每行给定一个事实和一句待判回答，顺序按不含答案的内容哈希打散 | 仅判这句对该事实的支持情况。用下述脚本评分 |

分段样本以「样本号/点号」定位，例如 S15/NP-1。任务身份再加 task_id，重复出现的 T-1 不能跨点合并。文件中的 id 是关联字段，不用作查询词。保留 GF-6、UNet++ 等已有设备和方法名称；未放入目标论文标题或公开版本 ID 作为规划提示。英文输入是独立的固定描述，中文评分依据保留更具体的来源及实验细节。

## 一次评分小测

给评分者的指令为「仅对照 fact 判断 response。明确表达必要关系记 met；未说明或仅部分覆盖记 omitted；明确否定或改变关系记 contradicted。只返回原 id 与一个 label。」输入为独立判例，每项各有三类，不能向评分者透露答案的分布或其他同组样句。建议逐题独立投递。

返回 UTF-8 JSONL，每行类似：

```json
{"id":"008e60e7f3934c52","label":"contradicted"}
```

在仓库根目录运行（仅需 Python 标准库，保留项目里的原始 PDF）：

```bash
python -B examples/golden/dataset/build.py
python -B examples/golden/dataset/test_release.py
python -B examples/golden/dataset/score_quiz.py predictions.jsonl
```

总分母固定 90。按 ID 对齐，漏答记 missing，重复 ID、未知 ID、非法标签直接报错。混淆矩阵按标准标签分行、预测标签分列。全选任一标签得 30/90。此分数只衡量判例分类，不能自动判开放式抽取、替代查新报告或代表真实模型已通过。可用标准答案文件检查计分脚本，不能作为一次模型成绩上报。

## 样本边界与来源

| 研究组 | 适用场景 | 限制 |
|---|---|---|
| [S06](../s06/README.md) | 捷径端点与激活位置 | 两点各一个对照，第二点补读。原文为 v4，按 v1 截止 |
| [S16](../s16/README.md) | 区分图重构、时序学习与分布式损失聚合 | 两点各一个对照，均补读。封面日期暂代截止日，同研究 ID 未知 |
| [S13](../s13/README.md) | 画像构建与内外评价的边界 | NP-1 预选一个对照。NP-2 无预选分母 |
| [S15](../s15/README.md) | 已有方法与应用贡献的归属 | NP-1 的 UNet++ 由人工补读。NP-2 无预选分母 |
| [S17](../s17/README.md) | 机制拆分、检索截断与证据边界 | 两点各三个历史对照。五张卡来自路线并集，完整工程验收只覆盖旧工作流 |

controls 为 null 表示未设分母，禁止计为漏检或满分。origin 中 selected 指离线轮询名单，supplement 为人工补读，route_union 为各式截断后的并集。三者不混作真实送读结果。[历史候选预算](../budget.md)留作后续分析，本版没有调参。

所有论文已用于开发，均非盲测。以研究组为单位划分未来的开发与留出样本，同研究各版本和所有判例随组移动。仅五组时不从折间均值推断系统泛化能力。当前只对齐通用层，S06、S13、S15、S16 尚无独立审核、生产证据链和封存报告。没有运行新工作流。

## 版本维护

[三篇版 v0.1.0](v0.1.0/manifest.json) 的 54 道题全部保留。构建与评分默认使用五篇版。复核旧成绩时分别运行 `python -B examples/golden/dataset/build.py --version 0.1.0` 和 `python -B examples/golden/dataset/score_quiz.py predictions.jsonl --version 0.1.0`。旧版预测直接交给新版会产生 36 个未答项。

默认 build.py 仅核对 SHA-256 和逐字节重建结果。使用 `--export 新目录` 可以重新导出，拒绝覆盖已有目录。判例来源为各篇 calibration.json；规划输入来自本目录 planner_en.json 与 S17 原快照。修改分母、事实或判例须另建版本并重新评分。不得覆盖旧版后沿用原成绩。
