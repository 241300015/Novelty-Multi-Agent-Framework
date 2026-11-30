# 模型调用账本

每个 P1、P2 或 P3 物理运行单独开启账本，登记模型、调用上限及其覆盖的名义单元。开始请求前，SQLite 事务核对模型、端点和该运行的剩余调用名额。未派发的尝试有独立记录。发生失败或退出后，重试使用新的物理运行编号。P1、P2 使用冻结的 OpenAI Luna 端点。P3 使用冻结的本地回环端点，并在派发前拦截本地服务器无法执行的强制工具选择。应用自身的角色、阶段和资源限制继续生效。

## 公开回执

`calls.jsonl` 每行对应一个模型调用编号。主要字段如下。

| 字段 | 解释 |
| --- | --- |
| `physical_run_id`、`experiment_phase` | 物理运行编号和 P1、P2 或 P3 |
| `phase`、`stage`、`stage_id`、`point_id`、`task_id` | 角色及正式 Runtime 上下文中可用的追踪编号 |
| `admitted`、`transport_invoked`、`outcome`、`milestones` | 安全名额占用、物理传输尝试、生命周期结果和节点时间。进入传输后失败也占用物理尝试 |
| `request_sha256`、`response_sha256`、`usage_receipt_sha256` | 可用本地原件的内容哈希 |
| `started_at`、`finished_at`、`latency_ms` | 单条调用时刻和耗时；实际运行墙钟时间保留在预算复核文件 |
| `retry_of`、`retry_attribution` | 在同一任务和角色中，前一个相同请求在物理传输后失败或取消时的推定重试关系 |
| `input_tokens`、`output_tokens`、`cached_input_tokens`、`cache_write_input_tokens`、`reasoning_tokens` | 回执可识别的输入、输出、缓存读写及推理 Token。推理是输出的细分项 |
| `usage_state`、`pricing_basis`、`actual_bill` | 用量状态、估价依据和实际账单。经派发但缺少用量的估价留空。本地 Qwen 单列为计算开销未折价 |

`budget-reconciliation.json` 提供账本哈希、按运行及模型和角色的分组账、名义单元映射、剩余额度、已知消费小计、缺测用量和原件哈希校验结果。已知小计只汇总有对应回执的调用。请求 Provider 和读取 Reader 的物理活动由正式 Runtime 或实验运行器的独立回执记录。

Luna 按 Standard USD 每百万 Token 输入 0.10、缓存读 0.01、缓存写 0.125、输出 0.50 估计。输入超过 272,000 Token 时，整条请求的输入计价乘 2、输出乘 1.5。若回执省略缓存细分，无法识别的输入暂按普通输入计价，并标明假设。人民币小计使用固定的 7.2 场景汇率；实际账单字段留空，由独立账号账单核对。实验调用限制按次数执行。[OpenAI Luna 官方定价](https://developers.openai.com/api/docs/models/gpt-6-luna)

## 本地原件与复算

默认原件目录为 `outputs/formal-revalidation-ledger/private/`，受仓库输出忽略规则保护。账本使用 `dispatch.sqlite3` 逐条写入；以 `raw/{sha256}.json.gz` 保存模型发出的序列化请求、已接收并可解析的模型响应对象、有报告的 usage 对象及错误原文。哈希基于 gzip 解压后的 UTF-8 JSON。主线客户端在响应无法解析或消息信封校验失败时只公开相应传输节点和可取得的 usage，失败回执会标明实际可用档案。请求头中的密钥不进入请求负载档案。公开文件只含追踪字段及哈希。Qwen 的输入 Token 来自本地服务回执，无法单凭计数验证服务器是否完整接收输入。

在 WSL 的实验 Worktree 根目录、使用项目虚拟环境重建公开快照。

```bash
python -m scripts.formal_revalidation.ledger --publish
python -m pytest -q tests/test_formal_revalidation_ledger.py
```

调用取消后，如果客户端随后在当前进程获得响应，账本会保留取消节点及后到的回执。进程退出、传输不返回或回执遗漏时，保留缺测状态。发布前待运行进程结束并重新导出，可以纳入已经保存的迟到回执。
