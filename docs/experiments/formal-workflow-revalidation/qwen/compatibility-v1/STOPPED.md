# Ollama 兼容复跑结项

12 个条件中只有 Sketch-DBH A 组 K=8 首轮实际派发。WSL 会话重启打断了 Reviewer，另外 11 个条件未派发。账本中的结束时间是新 WSL 启动时间给出的上界。根据用户指示，此前的 Ollama 条件在此结束，后续模型对照使用实验室的 8000 接口。[中断记录](wsl-interrupted-attempts.json) · [逐次记录](runs.jsonl)

- 59 次已派发调用留下了账本记录。Researcher 收到 23 条 HTTP 200，其中 6 条使用兼容后的严格 `research_card_selection` Schema。Validator 接受了 4 张卡。Reviewer 收到 32 条 HTTP 200，另有 4 次已派发的调用没有响应回执。最终评审和采纳状态缺测。[调用摘要](calls.jsonl)
- 运行期间有两次可核验的输入截断。北京时间 11:46:19 和 11:47:41，Ollama 将分别为 8,861 和 10,029 token 的输入截为 8,192 token。日志能定位到本物理运行区间，单次请求归属未核实。
- 169 个原始回执散列中有 21 个对应文件在 WSL 重启后只剩零字节。缺口涉及 Reviewer 的 7 份请求、7 份响应和 7 份用量回执。已搜索相同散列的本机副本，并比对留存响应和阶段产物中的原始对象，未找到字节一致的来源。公开脱敏账本保留缺失散列。本机原始回执位置为 `outputs/formal-revalidation/qwen-compatible-v1/ledger/raw`。[散列核对](budget-reconciliation.json)
