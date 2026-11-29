# D、F、G 模型运行记录

三组都沿用上轮冻结的模型 ID、温度 0.2、输出上限 2048 和 JSON 输出模式。Luna 请求 api.openai.com，本地 Qwen 请求先前验证的 WSL 回环端点。每一次 API 派发批量处理同一启动的路线。输入、完整响应、供应端 token 计数与耗时分别记录在 `model-runs/{luna,qwen}/{D,F,G}/案例-重复.json`。程序只从环境读取凭据。原有 B 规划的模型调用另计，可在共享基线中复算。

## 两种选组决策

D 只打开对应 B 草稿和查新点。三个概念组使用从 0 开始的索引。每条合格路线必须给出一个不同组的二元组合、检索意图、剩余组的核查项、路线选择理由。G 在对应完整三组表达式收到真实零命中后决策；请求中有完整表达式、截止日、反馈状态和数量。原始网页由归档缓存键和 SHA-256 关联。未向任一选组模型提供候选文章、标签或删组检索结果。

G 模型一次性选择停止或授权最多三个不同的二元表达式。后续备选仅在前一检索式仍真实零命中且有预算时生效。这是“一次反馈决策”的实现，无法据此评估每次追加查询后都要求模型重新决策的多轮方案。未经验证或缺路线的响应保留原始证据，记为无有效决策。合法输入中没有符合条件的路线时跳过调用。

## 运行

从本目录运行；Python 环境与上轮实验一致。将 `/path/to/project/backend/.env` 替换为当前 Novelty 项目的有效 API 配置，文件中实际使用 `OPENAI_API_KEY` 或 `LOCAL_VLLM_API_KEY`。输出目录内已有的实验记录会复用。完全重新采样应使用干净工作树和空的 `model-runs/`，并复用同一份旧试验归档。

```bash
for model in luna qwen; do
    for strategy in D G; do
        python decisions.py --model "$model" --strategy "$strategy" --env-file /path/to/project/backend/.env
    done
    python f_planner.py --model "$model" --env-file /path/to/project/backend/.env
done
```

`decisions.py` 的 `eligible()` 决定选组输入和零命中触发，`messages()` 生成完整提示，`normalize()` 逐条校验并生成不依赖自然语言解析的查询索引。F 的单次 Planner 使用 `f_planner.py`，其验证失败与凭据故障均单列于 F 原始记录。
