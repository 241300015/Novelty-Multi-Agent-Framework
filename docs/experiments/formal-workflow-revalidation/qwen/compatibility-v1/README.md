# Ollama 选卡传输兼容复跑

原 P3 实际启动后，Ollama 0.24.0 在将 `research_card_selection` 的 JSON Schema 转换为生成语法时返回 HTTP 500。失败路径为可空 `no_evidence_reason` 的字符串分支。正式所用的 `\S` 允许匹配字符串中的任意非空白字符。该版本转换器只接受带首尾锚点的正则。[实际诊断](../../qwen-schema-diagnostic.json) · [Ollama 转换器](https://github.com/ollama/ollama/blob/v0.24.0/llama/llama.cpp/common/json-schema-to-grammar.cpp#L319-L325)

兼容版仅为固定本地模型的这一类出站 Schema 移除该 `pattern`。发送给 Ollama 的结构仍为严格 JSON Schema，保留引文选项枚举、字段和原有 `minLength`。收到响应后，同一个正式 `ResearchCardSelectionDraft` 仍会拒绝空白原因，校验卡片和原因的互斥关系。Writer、引用范围、材料版本、提示、采样和模型部署保持原比较条件。8 个实际失败载荷已在离线序列化中验证该唯一字段差异，另验证了 Unicode 空白以及假定响应的正式拒绝行为。

原条件与兼容条件使用不同的物理编号和账本。兼容版覆盖原 P3 的全部 12 个注册条件，冻结候选和预算与原 P3 一致。模型对照解读包含部署和传输差异。8,192-token 的窗口由实际加载回执验证，逐请求完整输入可见性取决于本地运行时回执。

```sh
locked_sha=$(python3 -m scripts.formal_revalidation.qwen_recovery prepare)
python3 -m scripts.formal_revalidation.qwen_recovery run --manifest-sha256 "$locked_sha"
python3 -m scripts.formal_revalidation.qwen_recovery publish
```

启用 [固定本地配置](../../QWEN-PREFLIGHT.md) 后运行。上述第二条命令发起本地实际推理。复算使用独立账本、运行记录及证据评阅。
