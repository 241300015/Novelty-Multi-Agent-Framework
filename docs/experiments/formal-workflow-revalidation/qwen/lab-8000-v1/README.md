# P3 实验室 vLLM 复跑

按用户指定使用实验室 vLLM 的 WSL 转发地址 `http://127.0.0.1:8000/v1`。服务返回 `qwen2.5-7b-instruct`、vLLM `0.8.5.post1` 和 65,536 token 上下文。只读预检使用携带工具定义的短控制文本验证 tokenize 协议，没有发出生成请求。

沿用原 P3 的 12 个案例、策略、返回数和重复组合。候选池、正式 Validator、下游预算和 Researcher/Reviewer 输出预留均沿用原 P3，继续使用原始严格选卡 JSON Schema。模型和服务端上下文是部署差异。发布数据记录新的物理运行标识、冻结输入指纹和独立调用账本。

每次生成前使用同一服务的实际 tokenizer 计数。正式客户端遇到计数不可用或证实超限时，在生成传输前拒绝请求。服务返回 usage 时还逐条核对输入计数。

## WSL 复现

在实验工作树使用该项目 Python 环境。凭据沿用现有私有配置的 `LOCAL_VLLM_API_KEY`。

```sh
export PYTHONPATH=.:backend/src
locked_sha=$(python -m scripts.formal_revalidation.qwen_lab prepare)
python -m scripts.formal_revalidation.qwen_lab probe
python -m scripts.formal_revalidation.qwen_lab run --manifest-sha256 "$locked_sha" --env-file /path/to/private/backend/.env
python -m scripts.formal_revalidation.qwen_lab publish
python -m scripts.formal_revalidation.lab_context
```

只有 `run` 会派发生成调用。归档原始供应商记录保存在本机实验输出目录。
