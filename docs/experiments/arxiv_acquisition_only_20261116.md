# arXiv 获取侧验证（2026-11-16）

本轮只调整获取与持久化。搜索摘要保存在 `references/list.json` 的 `SourceRecord.abstract`，不再创建摘要 `.txt`；arXiv 全文保存原 HTML/PDF 并登记 `materials.json`。获取流程不调用 Reader、不生成解析文本或定位索引。既有 Reader、LLM 消费 DTO 与元数据身份验证实现保持本轮开始时的内容。

## 真实联网验证

使用 `experiments/arxiv_material_smoke.py` 获取 `2402.03300v1`（DeepSeekMath）：一次按 HTML → PDF 默认顺序获取 HTML，一次显式请求 PDF。这是两次成功获取，不能据此宣称真实网络上的自动回退也经过验证；回退由自动化测试覆盖。

| 原文件格式 | JSON 摘要字符数 | 原文件字节数 | 哈希及落盘校验 |
| --- | ---: | ---: | --- |
| pdf | 1053 | 1843099 | 通过 |
| html | 1053 | 463084 | 通过 |

输出位于仓库忽略的 `outputs/arxiv-acquisition-only-20261116/`。两次运行共登记 2 份 raw、0 份 parsed，目录中没有 `.txt`。原文件按 `documents/<work_id>/raw/<artifact_id>.<ext>` 保存，文件描述记录来源、观测版本、媒体类型、大小和 SHA-256。

## 回归验证

相关测试共 **486 passed in 10.85s**，覆盖原文件保存、格式回退、版本绑定、失败保留摘要、并发持久化、重复获取、预算限制、共享 schemas、元数据验证及既有 Reader/消费链。新增测试禁止获取流程构造 Reader，并检查原文件不会作为旧文本读取句柄暴露。

历史消费链测试显式提供旧格式全文样本，不再依赖搜索自动生成摘要文件。另以本轮开始时的 SHA-256 快照确认 Reader、消费 DTO、检索投影、证据验证与元数据验证相关实现未发生本轮修改。`git diff --check` 通过。

## 边界

这是获取侧验证，不是新原文件到 LLM 的端到端消费验证。编排继续返回既有 `ResearchBundle`，不增加消费侧不认识的字段；原文件描述由 Provider 的 `MaterialAcquisitionResult.materials` 返回并持久化到 registry。其他数据库的原文件全文获取尚未迁移，已有历史派生文件保留。
