# P1 执行与复算

正式入口使用 `scripts/run_full_workflow_live.py`。两份 PaperInput 都来自已实际运行过的完整样例，见 [样例注册](../p1-inputs.json)。运行器重新提取查新点，历史查新点在事后核对。

| 样例 | 物理启动 | CLI 目录 | 启动记录 |
|---|---|---|---|
| MF2033k6lC | `p1-mf-01` | `0001` | Extractor 收到 OpenAI HTTP 401 `expired_secret_key` |
| MG19333vrw-debug-full-20260907 | `p1-mg-01` | `0002` | 独立的第二份完整样例 |
| MF2033k6lC | `p1-mf-02` | `0003` | 凭据来源优先级使过期值覆盖已选凭据，Extractor 再次收到 HTTP 401 |
| MF2033k6lC | `p1-mf-03` | `0004` | 定向分离 OpenAI 与 Springer 凭据后的正式恢复启动 |

生效配置由 [P1 Luna profile](luna-profile.json) 和主线默认配置合并。Planner A 为单阶段，每份计划一次模型调用，三条独立路线。`candidate_limit_per_task=8` 约束每次结构化发现中当前 Provider 的去重候选，`per_query_limit=8` 约束每条实际查询的返回深度。不同 Provider 或研究轮次分别生效。单次发现的逻辑查询上限为 6。P2 的 K 口径是冻结候选序列的前 K 个作品。

在 WSL 实验工作树根目录使用项目兼容的 Python。`--env-file` 指向被授权的 Springer 凭据来源，`--openai-env-file` 指向被授权的 OpenAI 凭据来源。现有参考文献缓存经正式 manifest 核对后可复制到 P1 隔离目录。`prepare` 仅做离线配置和输入准备，检查现有进程与指定文件中是否有必要的凭据字段。工作流送出请求以实际运行回执为准。已使用的物理编号保留。

```bash
python -m scripts.formal_revalidation.p1 prepare --env-file /authorized/preflight.env --subject-cache-root /path/to/existing/outputs
python -m scripts.formal_revalidation.p1 run --sample mf --attempt 3 --env-file /authorized/springer.env --openai-env-file /authorized/openai.env
python -m scripts.formal_revalidation.p1 run --sample mg --env-file /authorized/springer.env --openai-env-file /authorized/openai.env
python -m scripts.formal_revalidation.p1 status
```

完整样例串行，流程内部并发 4，最大两轮。总模型调用上限 630。运行时 Provider 默认物理请求额度 48，按阶段调用及并行任务作用域，研究任务为 48，Validator 为 120。Researcher turns、总工具调用、Reader 次数和累计字符上限分别为 144、90、78、576000。数据库工具额度为每研究轮 12 次，Reader 单次仍为默认 8000、最大 16000 字符，Reviewer 沿用正式预算。每次实际生效配置与提示指纹见隔离目录 `experiment-manifest.json`。

## 归档 arXiv 版本核验

```bash
python -m scripts.formal_revalidation.p1_exact_metadata
python -m scripts.formal_revalidation.p1_exact_metadata --execute
```

默认命令只解析历史卡的材料绑定与 P1 已有回执。正式自然流程若已实际派发 Validator 阶段的 arXiv 精确版请求，则辅助命令跳过。两份正式样例进入终态、且没有这类自然请求时，`--execute` 可触发一次单样本补测。从冻结的七张身份卡中选出 `card_271c54e8c1bec07e49ded249`，按当时实际引用材料绑定的 `2203.10983v1` 走正式默认四源注册。只提交公共 arXiv ID 和版本，由现有适用性规则调度。通过状态要求实际精确版 HTTP 200、解析到绑定版本且该版本日期等于冻结的 2022-03-21。补测无模型调用，生成独立结果，不作为 P1 自然覆盖或正式采纳的证据。

## 原始回执索引

路径以下以工作树根目录的 `outputs/formal-workflow-revalidation/p1/` 为起点。

- `inputs/<paper_id>/` 保存已登记的完整输入和相配的参考文献缓存，`preflight/` 保存离线 CLI 检查。
- `runs/<number>/run.json` 保存 CLI 状态、耗时及正式报告路径。对应的 `result.json` 与 Runtime、Reviewer、Integrity 用于独立复核。
- `http/<physical_run_id>.jsonl` 记录每次收到 HTTP 状态或发生传输错误的交互。重试与跳转分别记录，缓存命中无 HTTP 回执。Provider 原生解析结果与 HTTP 状态分别复核。Springer 的 Meta API 和 Open Access API 使用受观察的 HTTP 通道。成功空返回须结合正式搜索结果判断。
- `status/<physical_run_id>.json` 汇总各次终态及产物哈希，`logs/` 保存原始 CLI 输出与异常。
- `archived-exact-metadata/` 仅在独立补测派发后生成。结果附独立 HTTP 计数、接受到的版本历史和回执哈希。
