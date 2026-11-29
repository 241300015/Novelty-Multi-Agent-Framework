# 调用、工具和阅读轨迹的公开记录

从 [index.json](index.json) 可查每次终止的物理运行、文件摘要和应有的请求、响应数。模型尝试、角色、用量、缺失值、预留及费用以实验目录的 [calls.jsonl](../calls.jsonl) 为准。调用通过 `call_id`、`physical_run_id` 与对应名义单元关联。共享输入的 K 条件沿用同一次真实执行。

| 路径 | 保存内容 |
| --- | --- |
| `calls.jsonl.gz` | 每次尝试的请求体、服务实际返回的响应体、工具调用与选项、结构化输出、开始结束时间和私有原体的 SHA-256。缺响应记录为 null。 |
| `objects.jsonl.gz` | 请求消息和工具 schema 的内容寻址字典。调用中的 `{"_ref":"…"}` 对应此文件中相同 SHA-256 的 value。 |
| `runs/<physical_run_id>/` | 当前运行实际产生的任务输入、Researcher 结果和草稿、Validator 判定、Reviewer 卡和点级决策、Gate A 前后结果、启动和终止状态。缺失文件可与该次停止阶段核对。 |
| `runs/<physical_run_id>/tools.jsonl.gz` | 按执行顺序的工具名、角色、精确结构化参数、成败、回执、耗时及定位。正文值转换为摘要指纹。 |
| `reader-coordinates.jsonl.gz` | Reader 实际取得的作品、制品、读取编号、字符区间和片段 SHA-256。同一读取在不同来源文件中可出现多次；唯一阅读数须按运行及读取编号去重。 |

JSON 字符串内嵌的对象按原次序保存到 `_decoded_json_text.parts`，并保留原字符串哈希。长段论文内容、摘要、引用原句和阅读文本通过 `_omitted`、字符数、字节数和 SHA-256 与材料索引、引用 ID、页或字符位置对应；某段论文被模型原样重复时，发布版以 `[source-span …]` 保留其位置。工具选择、参数和模型的分析判断仍可查看。访问令牌、私有地址和机器路径在导出时过滤。

在仓库根目录运行以下命令。第一条只使用已提交的归档复核清单、每条调用、消息摘要、结果文件及公开范围。第二条从实验机器上的精确原始记录重建发布版。运行中可用 `--snapshot` 临时导出已经结束的运行，完整交付使用默认导出。

```bash
python scripts/return_count/publish_traces.py --verify
python scripts/return_count/publish_traces.py
```

精确的请求/响应留在本机 `outputs/return-count-budget/raw/`，Reader 的原始逐运行结果留在本机实验目录的 `raw/`。SHA-256 按 API 解压后的原始 UTF-8 JSON 字节或原始运行文件字节计算。本机第三方全文的哈希与历史来源在[材料说明](../materials/README.md)中。查看公开记录无需凭据，也无需调用模型或 Provider。
