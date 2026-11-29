# Researcher 上下文压缩

本词汇表保留已封存的 Researcher 通用上下文压缩设计术语，仅供理解历史讨论，不代表现有能力或当前实施要求。封存于 2026-11-02，见 [设计封存记录](docs/archive/20261102_generic_context_compression_design.md)。

## 术语

**上下文压缩 Agent（Context Compression Agent）**：只对收到的上下文进行通用整理与压缩的 Agent，不参与 Researcher 的相关性筛选、构卡或证据判断。其输出保留内容的来源性质及可追溯关系。
_Avoid_：研究评审 Agent、证据筛选 Agent。

**可压缩上下文（Compressible Context）**：由 Harness 指定、允许被压缩状态替代的上下文部分；其中不同来源性质的内容均可改写压缩。

**受保护上下文（Protected Context）**：当前执行所必需、不能由压缩 Agent 改写的规则与绑定，由 Harness 确定其范围。

**来源编号（Source Reference ID）**：标识原始上下文轨迹中一个确定片段的稳定编号；一条压缩记录可以关联多个来源编号。来源可定位不等同于压缩表述准确。
_Avoid_：用压缩记录的位置代指原始来源的位置。

**构卡来源选择（Card Source Selection）**：Researcher 根据压缩状态及来源索引选择拟用于构卡的原始材料的过程；选中来源不等同于已完成构卡或已验证证据。

**压缩完成（Compression Completion）**：指定原始范围已纳入通过有效性检查的压缩状态；不代表 Researcher 已完成基于这些材料的研究判断。
_Avoid_：研究完成、构卡成功。

**研究完成（Research Completion）**：指定研究范围已有有效研究结果，或已有明确的业务排除结论；仅完成压缩、来源选择或原文恢复不构成研究完成。构卡判断完成可以形成卡片，也可以得出不成卡的业务结论。
_Avoid_：用压缩完成代指研究完成。

**原始上下文轨迹（Original Context Trace）**：Researcher 执行过程中产生、尚未经压缩改写的上下文记录，是核对压缩结果的原始材料。其中的文献原文、工具结果、Agent 推断、计划与失败记录具有不同的来源性质。
_Avoid_：用“论文原文”指代全部压缩材料。

**压缩状态（Compressed State）**：对交给压缩 Agent 的上下文进行整理后形成的精简表示；不同来源性质的内容均可压缩，但仍须能够区分其来源性质。压缩状态不等同于原始轨迹，也不能作为文献逐字引文。
_Avoid_：原文、完整证据。

**压缩质量评审（Compression Quality Review）**：将压缩结果与原始上下文轨迹对照，评价信息保留、遗漏和归属的工作；它不同于结构、索引和大小检查。
_Avoid_：用“校验通过”代指“语义无遗漏”。
