# Compact Agent Trace 回放核验补充记录

配合[四组正式运行记录](compact-trace-20261213.md)查看。以下路径均相对于实验 Worktree。独立核验材料在 outputs/trace-comparison/replay-review/，原始请求、论文和报告均留在本地。

## 如何复核一轮

从项目根目录运行以下只读命令。第一个命令展开一个模型调用。第二个命令逐流检查重建请求、发送指纹和引用复用。第三个命令统计运行目录、阶段和计费。

```bash
export PYTHONPATH=backend/src:.
python scripts/read_runtime_trace.py outputs/trace-comparison/luna/0001/MF2033k6lC/runtime/run-218bbafd728d4392ad6d8ff52097dfb1/traces/stage_0009.jsonl --call llm_0022
python scripts/profile_trace_streams.py outputs/trace-comparison/luna/0001/MF2033k6lC/runtime/run-218bbafd728d4392ad6d8ff52097dfb1/traces
python scripts/audit_compact_trace.py outputs/trace-comparison/luna/0001
```

打开 replay-review/luna-llm_0022.json 可看同阶段序号 223 至 236。NP-1、T-1 的 Researcher 收到 5 条消息，选择 v2_0，随后 Reader 返回一段摘要。模型耗时 1715 ms，输入 6054，其中缓存命中 1397，输出 18，估算 0.00351842 元。请求规范化 SHA-256 为 c196debdf0fa7c3538f1cca969b2c3fc984b3ba74d7be2072c0660cd790e8ff5。序号是跨流全局分配，本样例中间跳号属于其他流。

回放校验针对发送的 JSON 参数，未含 HTTP 头。模型输出为客户端可见的解析结果。129 个 tool.end 的 parent_llm_call_id 均为空，示例中的先后关系来自同一流的事件顺序。建议在 Harness 选择 option_id 后显式传递发起调用 ID，保留任务复合键和子角色。错误事件也应直接携带恢复动作及纠正调用 ID。

## Luna 阶段用量

|阶段|请求|输入|输出|输入峰值|估算元|
|---|---:|---:|---:|---:|---:|
|提取|7|117703|6932|19628|0.130884|
|FB4|4|5904|1466|1483|0.010589|
|研究|101|1057304|1818|18456|0.480468|
|制卡|10|245069|5009|42643|0.238589|
|评审|83|1198234|7103|37356|0.567235|
|综合|1|9282|906|9282|0.011615|

实际读取按命名空间、Work ID 和材料类型计。32 篇有摘要，9 篇有正文片段，两类合并后 32 篇。物理请求中检索 22 次、全文相关 68 次、元数据 10 次，均 HTTP 200。单卡评审完成状态中 reviewed 6、insufficient_evidence 3。正式报告 6.3 节按 NP-1 至 NP-4 分列 2、3、2、2 张，仍无可判定的点。19 个 correction 都是检测事件，其中元数据未匹配 11、身份冲突 8，不能按 19 次付费重试统计。

## 存储复验

|组|逻辑字节|文件系统分配字节|复用引用数|按流 zlib 试压字节|
|---|---:|---:|---:|---:|
|4B|5711925|6361088|14|50039|
|9B|5692692|6356992|8|64393|
|Luna|37246114|38649856|4379|1406547|
|Astra|7222909|7872512|6|150002|

前两列是各组 0001 目录。末列仅对已保存的 Trace 流逐文件内存试压，未改变原始文件。加入展开样例后，整个 Worktree 的 outputs 实测 59,857,927 逻辑字节，63,463,424 分配字节，含既有无关目录。比较时以四个独立运行目录为准。

replay-review/calls.csv 有 219 行请求，空白用量代表未知。各组同名 JSON 附带按调用和阶段的统计、读取集合及重复文件字节。独立使用每次调用记录的单价，对输入中的普通、命中和写入三部分分别计算，再加输出费用，全部 216 条有用量请求逐条误差小于 0.000001 元。Astra 首轮选择 read_all，第二轮输入 60903 Token，单次费用约 5.03 元。第三轮无用量，不计入已知费用。
