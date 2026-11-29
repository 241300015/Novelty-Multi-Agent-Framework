# Reader 摘要施工切片 · 独立审查记录

审查范围为本次新增的 record Reader 契约、读取器、研究工具接入及相关回归。审查子代理 reader_review 依据本次施工前的文件副本核对差异。第一轮提交问题，第二轮核验修复并独立重跑 5 个新增测试。第二轮通过。

| 第一轮问题 | 修复及验收 |
| --- | --- |
| P1：旧字符预算让 open 在低预算时被拒，摘要正文没有计入累计消耗 | open 预检为零；read 按请求、单次读取上限和引用范围预检，执行后按实际字符计费。Harness 小预算边界用例通过。 |
| P2：合法的 work_id=null 记录无法打开 | 句柄允许未归并的记录，以作用域、记录 ID 和摘要快照回查。带摘要的未归并记录通过注册器读取。 |
| P2：规范化请求带入旧模式默认字段，反序列化失败 | 为 request 模式只序列化该操作的参数，注册器 JSON 往返用例通过。 |

附带契约反馈已落实：操作与结果带版本，结果带 warnings，outline 使用有 section_id 和 heading_path 的条目。首期摘要返回空目录。max_tokens 用 UTF-8 字节数作为正文 token 的保守上界；工具响应的 JSON 元数据单独存在。

通过正式 ResearcherToolRegistry 阅读已保存的 arXiv 2402.03300v1。每次预算 128，9 个块拼回全部 1053 字符；在全新 Reader/registry 实例中用原 handle、block_id 和 locator 回查字符区间 [128, 256)，得到完全相同的块。block_id 为 b129e4ffe0b4d452db85b532c04cc65af2a5d56ff4dfa7cc98d6037de890490b。

最终相关回归 165 项通过，git diff --check 通过。本切片交付注册器调用、模型结果投影及摘要引用复读。默认研究策略菜单和 EvidenceCard 的摘要引用消费属于后续施工。
