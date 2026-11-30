# 已退役的 P3 工作站 Ollama 预检

现行 P3 使用 [实验室 8000](qwen/lab-8000-v1/)。以下内容保留原始工作站运行条件和回执。

原工作站条件锁定 WSL Ubuntu 24.04.4 LTS 中现有的 Ollama 0.24.0 和 `novelty-qwen3:8b-ctx8k`。模型是 Qwen3 8.2B、GGUF Q4_K_M，模型摘要为 `e737aff7b8d457961517eb4895c0c1c597867d943a7f8dc82965eb826de324b8`。系统识别到 NVIDIA GeForce RTX 4060 Laptop GPU，显存 8188 MiB。只读检查时 Ollama 没有已加载的模型，实际推理时的 GPU 驻留比例、峰值显存和吞吐量由运行记录另行测量。部署标识和 HTTP 状态见 [只读预检记录](qwen-preflight.json)。

上一轮本地 Planner 基准记录使用 `qwen2.5-7b-instruct`。旧部署的模型列表预检超时，P3 使用当前可访问的 Qwen3，跨轮次分析需记录这一模型与部署差异。[历史基准方法](../planner-group-ablation/model-methods.md)

## 模型配置与请求契约

- 运行入口用 `resolve_qwen_overlay()` 合并 [P3 模型配置](qwen-profile.json)，从环境变量 `NOVELTY_QWEN_BASE_URL` 读取现有服务的字面回环地址和 `/v1` 路径。客户端要求非空的 `NOVELTY_QWEN_LOCAL_TOKEN`，对现有无认证本地 Ollama 使用非密钥占位值 `ollama`。所有模型调用角色都使用实验别名 `formal-qwen3-8b-ctx8k`，该别名没有云端换模路径。[Ollama 本地兼容接口](https://docs.ollama.com/api/openai-compatibility#local-server-usage)
- 部署的 Modelfile 将 `num_ctx` 设置为 **8192**。模型架构元数据另列 40960。Modelfile 未声明 `num_predict`，Ollama 0.24.0 将请求中的 `max_tokens` 映射到该字段。Luna 的 Reviewer 输出上限 8192 在 P3 会与整个部署窗口冲突。P3 将该角色上限显式设为 2048，名义输入余量为 6144。P3 保留各角色设置的温度，Reviewer 以外的输出上限沿用各角色配置。温度通过请求传入，未显式给出 `top_p` 的 Chat Completions 请求在该版本使用 1.0。P3 使用服务支持的 `reasoning_effort: none` 关闭 thinking。[Ollama 0.24.0 请求转换实现](https://github.com/ollama/ollama/blob/v0.24.0/openai/openai.go#L547-L616)
- 生产客户端原样序列化选卡的 `response_format` 和 JSON Schema，Ollama 0.24.0 将 `json_schema.schema` 交给原生结构化输出路径。离线检查验证了模型别名、输出上限、请求结构和无换模路径。版本源码只读取 `tools` 数组，`tool_choice` 字段本身不生效。P3 的出站控制允许 `auto` 或省略此字段，指定 `none` 的请求必须省略工具数组。生产工作流仍校验实际输出结构与卡片数据。实际生成是否符合契约以正式运行计数为准。[离线载荷检查](qwen-offline-wire.json) · [Ollama 0.24.0 请求定义](https://github.com/ollama/ollama/blob/v0.24.0/openai/openai.go#L68-L109)
- 启动预检可以验证输出上限小于部署窗口。这个 Ollama 路径没有启用仓库的精确请求前分词检查，服务报告的 `prompt_tokens` 也无法独立确认所有发送内容被完整使用。保留 8192 窗口、原始 Prompt、材料、K、权限和读取预算，正式运行记录服务报出的长度、截断与失败迹象。上下文或输出边界影响 P2/P3 跨模型比较。
