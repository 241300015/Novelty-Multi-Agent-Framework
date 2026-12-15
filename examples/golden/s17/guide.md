# S17 分段试评

## v0.4 学术复核与工程验收

[学术判据](academic.md) 区分正文与摘要能证明的内容。先运行 `PYTHONPATH=backend/src:. python -B examples/golden/s17/academic.py` 核对预算和历史分母。v0.4 沿用 v0.3 的工程门控，补充引用核对和证据范围检查。

在仓库根目录启用 Novelty 环境。使用与 v0.2 相同的 PyMuPDF 和本地 v315 快照。可用 `--corpus` 指定路径。默认在临时目录验收，指定 `--output` 将结果保存在新目录，已存在的目录不会覆盖。

```bash
export PYTHONPATH=backend/src:.
python -B examples/golden/s17/validate.py --output outputs/s17-golden-v04
```

打开输出目录下的 `S17-MG19333vrw/rendered.md`。它由生产 Renderer 生成。若重新运行，请省略输出参数或换一个新目录。

| 位置 | 可核查内容 |
|---|---|
| retrieval-plans.json、references/list.json | 六式的离线回放与 42 个候选，原始 ID 保存在 external_id |
| research-runs/点号/T-1/attempt-1.json | 任务级 Evidence、实际摘要句的字符位置及卡片，按点号和任务号共同绑定 |
| evidence-cards.json | 本地 Validator 的接受与拒绝记录，未启用外部元数据服务 |
| novelty-reviews.json、integrity/gate-a.json | 两份点级审核和审核完整性，未模拟逐卡 Reviewer 调用 |
| report.json、integrity/gate-b.json | 四张核心卡支持有限比较，E5 仅为效果对照，两点均保留证据不足 |
| report-inputs.json | 本次运行的封存索引，供 Renderer 校验 |

验收沿用人工筛选和判断。脚本校验原始引文后，在规范化摘要中扩展到所在句，E3 还绑定下一句生成步骤。PDF 正文只供人工复核。使用导出的英文任务验证首轮绑定，编译 FB4 路线，检索结果仍取旧回放。没有运行在线搜索、模型或完整 LangGraph。五项反向检查分别修改引文、跨点绑定、缺少审核、报告跨点引用和封存后文件内容，均只操作副本。

## v0.2 教学材料与分段输入

先确定本次给模型看什么、在何处评分。不要把整个样例目录发给模型。下表中的名称均为 [flow.py](flow.py) 的导出参数。每次只向标准输出写一份 JSON。

| 想测什么 | 给被测端 | 评估端保留 |
|---|---|---|
| PDF 解析 | [原文](../../paper-samples/MG19333vrw.pdf) | parsed 的 74 页、paper 和四处原文定位 |
| 创新点提取 | paper | points 及 case.json 的 required、trap |
| FB4 规划 | points、tasks | plans 和各路线 verify_on_read |
| 编译与检索 | plans、tasks | candidates 和 replay.json 的逐式回执 |
| 替换整个检索模块 | points、tasks | 六篇历史对照、core、候选规模和分轮重合度 |
| 核心文献筛选 | points、candidates，按 ID 提供题录阅读权限 | core 和其余待核候选 |
| 跳过检索，直接阅读 | fixed --corpus 路径 | cards 及 trajectory.json 的差异说明 |
| 查新判断 | points、cards 和对应原文 | judgments |
| 报告撰写 | points、cards、judgments、实际检索回执 | report 的结构和 markdown 的正文 |

## 最短复现路径

在仓库根目录、Novelty 环境执行。无需模型或联网。

```bash
export PYTHONPATH=backend/src:.
S=examples/golden/s17
python -B "$S/check.py"
python -B "$S/flow.py" check
python -B "$S/flow.py" points
python -B "$S/flow.py" fixed --corpus "$HOME/download/novelty/arxiv/metadata/kaggle-arxiv-v315.jsonl"
```

最后一条按点输出固定创新点、任务、文献及摘要，跳过 Planner。NP-1 两篇，NP-2 三篇。两点各自使用 T-1，必须与点号一起索引。输出只含 references，不能按题名或与 subject_references 混用。省略 --corpus 时只给文献标识、题名和链接。要验证全文比较，另按 [trajectory.json](trajectory.json) 中的 PDF 页码回读，摘要无法替代正文。

## 一份评分样本

**提取**　假设输出为“每小节生成摘要，结构相关历史保留全部 token，其余只读摘要，当前小节只读因果前缀。推理时为每首歌动态选择最相似的八个小节用于细读。”

| 评点 | 第 1 项 | 第 2 项 | 第 3 项 | 结果 |
|---|---|---|---|---|
| NP-1 | 按小节汇总，满足 | 相关历史逐 token，满足 | 其余仅摘要，满足 | 3/3 |
| NP-2 | 未提语料按间隔聚合，缺失 | 动态选取与预选偏移矛盾 | 未说明由相对间隔控制可见范围，缺失 | 0/3，含实质矛盾 |

即使两点写成一段也按上述事实给分。同样错误在五轮都出现时，记录为 5/5 重复错误。完整保留该错误的稳定性信息。

**检索**　固定每式八篇，参考回放去重后命中 4/6，缺 1809.04281、2107.05768。2111.04093 出现在三条路线，只计一次。这是整篇范围内的 ID 命中，逐点分析须查看 candidates 的 origins（点、任务、路线、排名）。只取得一次回放，不能估计跨轮稳定性。重跑时分点报告每轮数量、两两 Jaccard、每篇出现轮数和空结果次数。双空记 NA，单空对非空记 0。不同预算分表。

**回读与判断**　四篇核心比较材料 E1–E4 来自本次候选，另加 E5 作为效果对照。E2 是后选近邻，不能追加入原六篇的分母。不能拿这四篇评估同一轮筛选的独立泛化能力。若输出用 E3 的结构控制加 E4 的重复统计推断“已有单篇完整实现”，即使五张卡全找对也判该推断错误。若补充新证据，单独复核后再改版。

## 校验范围

- [snapshot.json](snapshot.json) 固定 PyMuPDF 1.28.2、按换页符连接的全文摘要值、两点英文输入和 42 篇题录。paper 是纯文本 PaperInput 投影，包含双语摘要，未另行拆出图表、公式和参考文献。换解析器时可按页核对语义，哈希变化先另存对照。
- [trajectory.json](trajectory.json) 的 quote 来自 v315 摘要，合并连续空白后使用左闭右开字符区间。pdf_page 另指方法核对页。--corpus 同时核对快照、五份摘要和引文。v1 日期只用于筛选，当前 PDF 未锁定首版。
- [flow.py](flow.py) 通过项目 Schema 构造输入、FB4 计划、证据卡和报告。卡片相关度与置信度是填充必填字段的示例值，不作评分依据。未生成生产 evidence_ids 或封存清单，不能代替 Validator、Gate A 或 Renderer。这里的报告是人工整理的参照稿。
- 评分标准可用 rubric 导出。按节点保留原始分项，不合成总分。本例用于开发校准，未作跨论文验证。
