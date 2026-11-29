# Reader 首期施工任务书

状态：待实施。交付目标是让研究工具通过同一套 open/read 接口，按预算读取本地摘要或全文，并把返回块定位回实际来源。

## 起点与边界

获取侧已把摘要写入 list.json 的 SourceRecord.abstract，把 arXiv 原文件登记到 materials.json。现有 schemas/materials.py、ports/materials.py、LocalMaterialReader 和 MaterialStore 已有 open/read、来源绑定和定位模型。旧 Reader 的 HTML 路径含自定义 HTMLParser，PDF 路径已使用 PyMuPDF。施工从这些接口和调用点演进，保留历史文本和既有证据的可读性。

采用与 DataSearch 类似的分工：Reader 统筹选择、预算和返回值；内部适配接口声明支持的输入、可输出的表示以及如何打开和读取；成熟解析库处理具体格式。对模型只暴露 open 和 read。首期覆盖 JSON 摘要、HTML、PDF 的文本读取，XML 和 LaTeX 注册为可识别格式。上下文编排重构、其他数据库的获取、OCR 和 XML/LaTeX 解析器另行排期。

## 接口草案（实施时在 schemas/ 定义并版本化）

| 操作 | 输入 | 成功输出 |
| --- | --- | --- |
| open | source_record_id、part（abstract 或 full_text）；调用环境注入 subject_paper_id 和 namespace | status、handle、source_format、可选 outline、warnings。目录若可得，条目包含 section_id 和 heading_path |
| read | handle、max_tokens、可选 section_id；续读使用同范围的 cursor | status、blocks、next_cursor、warnings。指定范围耗尽时 next_cursor 为空 |

每个块带 block_id、kind、content_type、content、locator。source_format 描述读取的原件，content_type 描述实际交给模型的表示，如纯文本或 Markdown。为图像引用留扩展方式，首期能力按实测登记。handle 绑定作用域、记录版本、材料或摘要字段快照、适配器和解析版本；摘要按字段内容校验，不能因 list.json 中其他文献被更新而失效。相同快照和读取策略下引用可重放；预算分页不得改变已返回引用的含义。

open 对摘要直接定位字段；对全文先筛作用域、文献和版本，再筛适配器能力，最后按配置选择“输入格式 → 输出表示”。已登记但没有适配器返回 unsupported_format，缺材料返回 unavailable，解析或完整性错误单独报告。若支持打开失败后的回退，结果记录实际来源和原因。read 全程使用已绑定的来源；无法可靠解析的部分显式标记。游标仅能在原 handle 和范围下使用。

## 实施顺序与交付

1. 契约与兼容。盘点旧 MaterialOpenRequest、MaterialReadSlice、ResearchBundle、工具注册和证据校验的调用关系，确定新增字段和需要并存的版本。交付 schemas 模型、接口示例及新旧引用的兼容测试。复用 JSON、HTML、XML 与 PDF 的现有定位类型，为 LaTeX 包内文件和行号留扩展点。
2. 打通摘要。用一条已发现记录跑通真实工具入口的 open → read → 引用回查。先验证预算、作用域、空摘要和字段变更，建立最小可运行链路。
3. 接入 HTML 与 PDF。HTML 先试项目可用的通用解析库，PDF 先复用 PyMuPDF。适配层做库输出到内容块和来源位置的映射。用同版论文对照章节、段落、表格及公式；对无法可靠恢复的内容返回部分可读状态。只有样本暴露具体缺口时再比较其他库。
4. 校准优先级。复用现有实验和同版 HTML/PDF 样本，在相同模型、问题和预算下比较候选路径。记录可用信息、回答准确性、引用可定位性、token 用量及解析失败情况。将有证据支持的选择顺序写入 Reader 配置；XML/LaTeX 待有样本和适配器后加入比较。
5. 接入消费入口。让研究工具按请求取块，并用现有证据链验证引用。将历史文本样本和新原文件放进同一轮回归。先合入契约和摘要，再合入格式适配和实测配置，便于与 context-management 分支独立推进。

## 验收场景

- 从 list.json 读取完整摘要并定位到同一记录的字段；相同论文的 HTML 与 PDF 均能独立读取并回查到实际节点或页码。
- 同版本有多种材料时按配置选中可读表示；只有 XML 或 LaTeX 时报告格式尚未支持；只有不同版本时不得静默替用。
- 小预算连续读取能终止，片段可按顺序复原；超小预算或无法拆分的块有明确结果。跨作用域、过期或错配的 handle/cursor 被拒绝。
- 实际研究工具返回的块可由 LLM 消费，其引用可由现有或兼容后的校验器复核。旧证据样本仍通过。记录一次真实文献运行的输入、所选路径、输出片段和引用回查结果。

首个施工切片为第 1、2 项。其验收点是从已有 JSON 摘要经正式工具入口取得可引用内容块，再扩展到全文。