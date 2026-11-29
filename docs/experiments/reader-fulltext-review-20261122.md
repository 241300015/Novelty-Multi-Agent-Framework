# Reader 全文读取与引用回查

研究工具 reader 的 request 支持 operation=open、part=full_text、source_record_id。可选 source_format 取 html 或 pdf，用于只打开指定格式。默认对所选观测版本先试 HTML，再试 PDF。成功后用 operation=read、原 handle 和 max_tokens 分页；续读带 next_cursor 对应的 cursor。回查用原 handle 加 citation（返回块的 block_id 和 locator）。章节读取使用 open 返回的 section_id。正文为 text/plain，位置为解析文本的 Unicode 字符范围及原 HTML 节点 XPath 或 PDF 页码。

2026-11-22 在独立输出目录复制上次保存的 arXiv 2402.03300v1，从 ResearcherToolRegistry 显式打开两个格式。单次正文预算 4096，使用保守的 UTF-8 字节上界。所有页面顺序拼接后的 SHA-256 与对应解析文本哈希一致。新建 Reader 实例后重放含 reinforcement learning 的正文引用，逐字匹配，并用原始 HTML 节点或 PDF 页独立核验短语位置。

| 原件 | 读出字符 | read 次数 | 正文引文结构位置 | 对应解析文本区间 |
| --- | ---: | ---: | --- | --- |
| HTML | 89,194 | 22 | /html/body/div[2]/div[2]/article/section[1] | [8148, 11585) |
| PDF | 101,062 | 26 | 第 3 页 | [8156, 9601) |

完整句柄、块哈希和解析提示在工作树的 outputs/reader-fulltext-20261122/verification.json。HTML 使用 lxml，PDF 使用 PyMuPDF 的可提取文本层。表格布局、图片像素及 OCR 超出本次验证范围。定位精度为结构级，字符区间指向固定的解析文本。格式间字符数只用于复核执行结果。

独立审查子代理 fulltext_review 共审查三轮。第一轮报告异常编码或空文档中断回退、深层 HTML 被静默截断，以及碎片过多导致响应膨胀。修复后加测同版本回退，并限制每个响应的块数、目录项和提示数量。第二轮报告缓存损坏会误触发格式回退。修复后，缓存文本和映射异常统一返回 integrity_error。第三轮独立复跑全部 8 项新增测试通过。最终 191 项相关回归通过，git diff --check 通过。
