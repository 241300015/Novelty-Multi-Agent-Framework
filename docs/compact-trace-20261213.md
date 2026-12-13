# Compact Agent Trace 四模型实测 · 2026-12-13

四次正式入口运行中，只有 Luna 完成渲染。四个查新点均缺少可下结论的证据。失败组未执行的环节没有测量值，本轮无法比较四模型最终查新质量。每组仅一次，延迟包含跨盘 I/O、启动取证、排队和检索，不能据此排名。

## 输入和控制

工作树位于 /mnt/d/dev/codex/trace-comparison/Novelty-Multi-Agent-Framework。所有原始记录保留在该树 outputs/trace-comparison/，下称 O。逐阶段实例毫秒、按调用编号的输入长度、费用、目录字节数和事件数见 [数字记录](compact-trace-20261213.json)。各组在 O/{4b,9b,luna,astra}/0001 下，包含 run.json、effective-config.json、experiment-manifest.json、startup/source、MF2033k6lC/runtime/<run_id>/traces。O 下同名 .log 保留入口输出，*-audit.json 记录逐轮哈希、用量、耗时及状态。原始材料未纳入 Git。

- 论文《面向大规模动态图的图神经网络优化机制研究》，PDF SHA-256 为 1fa48a8cb5d121220ba897a051b1468c2f0cefa211a0f5311c1d74c47aed8c79。text_layer 共 90 页、81,079 字符。四份 paper-input.json 逐字节一致，SHA-256 为 89fcc578efcc840daa9c4e0698943314f794e096e176c067dbbd6e603d42ea66。
- 共用真实 arXiv 引文解析快照，91 条中匹配 18、未找到 73。各组 bootstrap.json 同哈希 42c3d70b2b354e064b939d87545195179120e77cd02bc0479a78a75f958b8037。共用预处理不计入单次耗时。WSL 下本地两端口、OpenAI 模型目录、arXiv API 与网页、OpenAlex、Crossref 均返回 200。正式检索只启用 arXiv。
- Novelty Conda，PYTHONPATH=backend/src:.，scripts/run_full_workflow_live.py --isolated-config，使用 O/*-run.json，顺序单次，无模型替换。FB4，2 轮上限，并发 4，模型最多 210 次，物理请求每阶段或任务 120，研究任务 32、验证 160。Reviewer 输出上限统一 8192，Extractor 4096。调试和 trace_mode 均开启。预检均提示 context_input_not_preflighted，未保证输入精确准入。
- DEV 使用各自端口和统一配置别名。Luna 使用 none 与显式缓存，Astra 使用 low、max_completion_tokens、严格结构化输出，省略采样参数和 Luna 专有缓存标记。所有请求模型名均与所属组相符。
- Bundle d81014497 基于 a5bdc71ae。9846bfbe2 增加 Astra 协议和费率，5e9acdf00 增加审计，78d96f373 为准入关闭的调用补记发送哈希。9B 启动时 HEAD 仍为 5e9acdf00，运行快照已含哈希补丁。逐文件核对 startup/source/backend 中的 Python 文件，只有 4B 的 model_client.py 与最终版本有差异。并行会话的审计脚本提交未改变后端。Linux 原生副本补丁前后离线回归均通过，补丁后 2511 通过、3 跳过、8 未选。跨盘原始回归也以 0 退出。

## 运行与用量

|组|入口秒|请求/有用量|输入|输出|缓存命中/比例|缓存写|估算人民币|
|---|---:|---:|---:|---:|---:|---:|---:|
|4B|154.05|4/4|55551|4376|825 / 1.49%|未报|本地|
|9B|333.49|6/4|40450|2953|0 / 0%|未报|本地|
|Luna|1238.18|206/206|2633496|23234|1020630 / 38.76%|672164|1.43938|
|Astra|110.88|3/2|72950|2384|0 / 0%|72944|5.93891 + 未知|

云端已报推理 Token 均为 0。本地未单列推理用量。9B 两次取消和 Astra 一次拒绝没有用量。无可靠纯解码计时。本地按零 API 费记，未估 GPU 成本。按 7.2 元/美元，普通输入量扣除命中和写入，分别计价。每百万普通输入、命中、30 分钟写入、输出美元单价取 [Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) 0.10/0.01/0.125/0.50，[Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) 8/0.40/10/40。已知合计 7.37829 元，非发票金额。未额外重跑。

## 质量与故障

- 4B 在提取阶段用时 78.0 秒。语义复核引用未核实的阅读位置，llm_0004 纠错消耗 17333 输入、1781 输出、35.01 秒，仍触发 model.output_reference。无正式查新点。
- 9B 提取 195.3 秒，形成 GSAERU、DSGNN、Sketch 图划分三个点。三项 FB4 规划并行，最长 60.3 秒。首个返回把概念组写为字符串，FB4RouteDraftSet 报 13 个校验错误，model.output.schema_invalid，策略 stop，其余两项取消。未检索。
- Astra 提取 40.7 秒。首次选择阅读，第二轮输入增至 60903，第三轮语义复核 HTTP 400，服务明确报告输出长度限制。按项目归入 model.request.http_rejected，不能断言具体需要多少 Token。后续可单独测试复核输出上限，保持同组预算对照。
- Luna 提取 52.0 秒。两轮语义修订将 DSGNN、Sketch-DBH 和基于损失的注意力聚合分开，另含 GSAERU。llm_0004–0007 修订和复核共 73946 输入、4648 输出，约 0.08328 元。4 项 FB4 规划最长 5.3 秒，4 项研究最长 734.7 秒，子阶段与并行时间不可直接相加。14 次数据库工具、115 次 Reader，候选审计中 32 个独立 Work 均有 read_id，不能据此认定全文通读。
- Luna 制卡 10，验证 86.2 秒，通过 9，另 1 张因元数据未匹配和年份冲突被拒。Reviewer 127.2 秒，9 条局部评审中 2 条 usable、7 条 partially_usable。仅 NP-3 完成候选选择，另三点选择不可用，显式丢弃 0。4 点均触发 synthesis_call_reserve_reached，评审预算耗尽，保留报告额度。Gate A 69.6 秒，综合 6.8 秒，Gate B 67.8 秒，渲染 3.65 秒。两道门通过，报告引用 9 张，4 点 verdict 全为空，能裁定新颖性的点为 0。报告可查证局部机制差异，不能据此认可论文首创性。
- 使用 tools.renderer.render_report 和封存 run ID 离线重渲染。简版逐字节相同，完整版 663 行中仅生成时间及 23 行相对路径变化，归一化后正文一致。

## 存储与追溯

|组|文件|目录 MiB|Trace 字节|同事件展开字节|节省|发送哈希吻合|
|---|---:|---:|---:|---:|---:|---:|
|4B|332|5.45|255638|264437|3.33%|未记录|
|9B|343|5.43|286754|286536|−0.08%|6/6|
|Luna|969|35.52|7927795|13709273|42.17%|206/206|
|Astra|333|6.89|519966|519911|−0.01%|3/3|

按文件逻辑字节统计，四组目录合计 55,873,640 字节。含预检、共享输入、日志、分析样例等的 outputs 在交付检查时 du -sb 为 59,786,423，du -sB1 为 63,389,696。Luna runtime 11.41 MiB，其中 Trace 7.56 MiB，候选文献 11.48 MiB，论文解析 1.18 MiB，原文引文 0.21 MiB。完全相同文件除首份外合计约 1.22 MiB。展开基线按同一批事件还原全部请求后用同格式 JSONL 序列化，未跑旧版，不能推断相对历史整目录的节省率。

219 次请求全部还原，事件序号连续，状态均可配对，包括取消与失败。215 次有独立传输哈希，全部吻合。4B 仅验证引用可还原。O/luna-llm_0004.jsonl 是展开样例。运行 scripts/read_runtime_trace.py <stage文件> --call llm_0004 可复核。scripts/audit_compact_trace.py 接受 0001 目录。

1. stage_0001 内 Luna 读前选择 1 次、提取 3 次、独立复核 3 次共享文件。research_card 有独立流。增加稳定的 agent_id、parent_call_id、角色和任务复合键索引，保留共享定义以免重复。
2. 共 12 条 error 事件有堆栈。4B 错误码仅嵌入消息，纠错未形成独立 correction。Luna 有 25 条业务失败记录、4 条停止决策，Trace 的 19 条 correction 仅为 detected 并指向侧文件。应关联 failure_event_id、恢复动作、重试调用和中断阶段，保留缺失用量的未知状态。
3. 对短流引用开销可能抵消收益。优先去重启动快照及重复 PaperInput，为长流做可定位分块压缩。保留完整性清单和原始出处。下一轮宜按查新点预留评审汇总预算，另做单因素实验，避免把报告生成成功误判成证据充分。
