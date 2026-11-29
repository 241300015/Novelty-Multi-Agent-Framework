# 正文理解补测依据

2026-11-16。正式对比见 [三款模型对文档格式的接受程度](../../reader-input-principles.md)。本目录保存测试依据，脚本不导入或执行正式工作流。

样本为 arXiv:2402.03300v1 的 S1.p1、S1.p2，加两份明确登记为合成的反事实改写。改写了数据量、分类器、正负样本来源、人工标注与更新顺序、与 GPT-4 的比较和中文基准结论。每份材料在所有格式中内容相同；LaTeX、HTML、XML、JSON 均做了反解析一致性检查；PDF 提取文本核对了词序，仅在核对时规范化排版空白和连字，实际发送文本不改写。

每份材料有 4 道直接事实题、5 道关系选择题、1 道缺失信息题。题目、标准答案及原文依据在调用前保存在 [manifest.json](manifest.json)。选择题顺序固定打乱；请求只含材料与题目，不含标准答案和依据字段。每个模型／表示独立读取两次，不复用答案。无文档对照单独检查猜答。

三款模型共完成 144 次读取，另有 3 次连通预检；Qwen 的 6 个 PDF 组合标为不支持。读取总用量为 141,834 输入、10,398 输出 tokens，不含预检和 PDF 按页解析费用。144 次请求均返回合法 JSON，无失败或截断；本次上传的 6 个 DS 临时 PDF 已全部删除。模型、调用参数、时间和用量见 [预检](preflight.json)、[运行配置](run_config.json)、[总量](summary.json) 和 [结束状态](run_end.json)。

正文六种文本表示中，GPT 和 DS 均为 54/54，Qwen 均为 52/54。Qwen 的两次错误均在合成样本的 P9，把“未观察到改善”选成“观察到改善”；直接事实题为 24/24，关系题为 28/30。这批样本没有观察到六种文本格式之间的阅读准确率差异，但 token 消耗不同。

GPT 原生 PDF 和 DS 图文解析均为 54/54；DS 文字解析为 36/54。后者对原始样本两次都返回全 null，其余两份样本全对。该路径中原始样本平均输入为 570 tokens，其他两份为 1045 和 1044。内部解析内容不可见，不能确定具体失败原因；低 token 不代表保留了相同信息。无文档对照中，GPT、DS 对 54 个原本可回答的问题全部拒答，Qwen 拒答 24 个、无依据回答 30 个；三模型对新增的 6 个缺失 GPU 信息问题均回答 null。

**评分说明：**数值和选择题答案严格匹配，不使用模型裁判。原始日志保留最初严格评分。检查回复后，仅对 P2 增加一条语义等价规则：正确分类器名称后附 `-based` 或 `-based classifier`，仍算读对名称。例如 `fastText` 与 `fastText-based classifier` 等价；错误分类器名称不接受。该规则修正 101 个形式差异，未修改标准事实、选择题或数值。最终汇总同时保留 `strict_correct` 便于复核；当前评分脚本哈希另存于 [scoring.json](scoring.json)。

数据：[逐表示汇总](aggregate.csv)、[逐请求原始回答及用量](requests.csv)、[逐题判定与原文依据](question_results.csv)、[离线检查](validation.json)。原始请求、API 响应、样本和执行时脚本快照位于 Git 忽略目录 `outputs/prose-accuracy-20261116/`。模型 ID 为 `gpt-6-luna`、`deepseek-flash`、`qwen2.5-7b-instruct`；DS 为可更新别名。GPT 无推理、DS 关闭思考，采样参数沿用服务默认值，输出上限 512 tokens。

范围仅为一个英文论文来源及改写变体；问题之间相关、两次重复也不构成独立大样本。这里测的是事实与关系理解，不代表开放式总结、整篇论文、跨文档推理、中文或长上下文表现。PDF 内部解析、缓存和模型更新可能改变结果。

复现时使用新输出目录，避免覆盖原始数据或重复计费：

```bash
python scripts/reader_accuracy_benchmark/prose.py prepare --out outputs/prose-accuracy-new
python scripts/reader_accuracy_benchmark/prose.py preflight --out outputs/prose-accuracy-new
python scripts/reader_accuracy_benchmark/prose.py measure --out outputs/prose-accuracy-new
python scripts/reader_accuracy_benchmark/prose.py export --out outputs/prose-accuracy-new --report-dir outputs/prose-accuracy-new-report
```

首次执行使用 `outputs/token-formats-20261116/.venv/bin/python`。只使用本地已有的原论文样本，不需额外下载或启动正式服务。
