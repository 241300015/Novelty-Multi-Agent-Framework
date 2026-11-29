# Reader 图表内容读取与真实模型 trace

同一版本 arXiv 2402.03300v1 的四个对象通过研究侧 Reader 执行 open、分页发现及 read(handle, object_id)。本次验证指定工具调用，随后将 ToolCallHarness 构造的消息用项目的 chat-completions 序列化器发送至所配置的 deepseek-flash。真实响应的 ID、usage、答案、工具请求和可见消息保存在 outputs/reader-content-20261122/。PNG 字节保存在 trace 旁边；wire_messages 用哈希代替 base64 以便人工核对。复测时相同 wire message 复用已取得的响应。

| 原件和对象 | 实际送入模型 | 观察结果 |
| --- | --- | --- |
| HTML Figure 2 | 来自同版本 HTML 引用的官方 pipeline.png，经尺寸限制和 PNG 编码后作为 image_url 图像部分发送。本次从已有实验原件按 URL 和 SHA-256 核对并登记。 | 图中右下是 “3. Discover Math-Related Domains”；模型回答第 4 步。 |
| PDF Figure 2 | 渲染该对象的第 5 页矩形，将 PNG 作为图像部分发送 | 同一方位问题也回答第 4 步。 |
| HTML Table 2 | LaTeXML 合并表头还原为 10 条列名路径，7 条数据行保留两个模型分组 | DeepSeekMath-Base 7B 的 GSM8K 与 Gaokao MathQA 回答为 64.2%、35.3%，与原表一致。 |
| PDF Table 2 | 原 PDF 缺少可靠的单层网格表头，返回第 8 页的表区 PNG，并在工具结果中说明原因 | 同一行和列回答为 64.2%、35.3%。 |

图像可达性通过实际消息、文件哈希及模型响应核验。以上四次观察不能估计模型准确率。新获取的 arXiv HTML 由 Provider 限量补存同版论文的图片，Reader 根据快照读取本地资源。离线 HTML 表格图像回退需要 Playwright 及 Chromium；资源或后端缺失时，结果会说明内容不可用。

审查子代理 object_content_review 执行三轮。首轮修复了 PDF 将首行数值误作表头、富内容单元格静默丢失、单张图失败阻断后续图片和无浏览器时异常逸出。第二轮发现并列子表只返回第一张，修正为完整对象渲染。第三轮独立复核，5 项专项测试通过，无跳过。最终相关回归 204 项通过，git diff --check 通过。
