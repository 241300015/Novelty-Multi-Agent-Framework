# arXiv 原始材料实测（2026-11-15）

分支：`fix/arxiv-provider`。范围：真实 HTTP 获取 → 原字节落盘 → 本地 Reader 解析 → 首段读取与 EOF；不含 LLM、搜索召回或完整查新工作流。

| 文献 | 请求格式 | 原文件字节数 | 解析字符数 | 获取 / 解析 |
| --- | --- | ---: | ---: | --- |
| [DeepSeekMath, 2402.03300v1](https://arxiv.org/html/2402.03300v1) | HTML → PDF | 463084 | 89724 | acquired / partial |
| [Attention Is All You Need, 1706.03762v1](https://arxiv.org/html/1706.03762v1) | HTML → PDF | 181069 | 39421 | acquired / partial |
| [DeepSeekMath, 2402.03300v1 PDF](https://arxiv.org/pdf/2402.03300v1) | 显式 PDF | 1843099 | 101062 | acquired / partial |

前两项首选 HTML 成功，未触发真实格式回退；第三项显式验证 PDF 获取。HTML 缺失时转同版本 PDF 的路径已通过 MockTransport 集成测试。

三项原文件均完整保存；partial 是 Reader 对图片未完整表示的标记，并非下载截断。解析上限 500000 字符，本轮三项均未触达。首段均返回 content，末尾均返回 eof；原文件、解析文本、map 的大小与 SHA-256 均经过核验。

本地输出：`outputs/arxiv-raw-live-20261115/arxiv-raw-smoke/references/`。
该目录的 `materials.json` 记录全部原始及解析描述；相同文献的 HTML 和 PDF 分别保存，解析结果各自绑定来源。
详细执行记录保存在 `outputs/arxiv-raw-live-20261115/verification.json` 与 `verification_pdf.json`。
下载文件及执行记录属于本地 outputs，不纳入源码提交。

可复现实测命令（已有依赖环境、项目根目录）：

```bash
PYTHONPATH=backend/src:. python -m novelty_agent_framework.experiments.arxiv_material_smoke --arxiv-id 2402.03300v1 --output-root outputs/arxiv-material-smoke
PYTHONPATH=backend/src:. python -m novelty_agent_framework.experiments.arxiv_material_smoke --arxiv-id 2402.03300v1 --format-preferences pdf --output-root outputs/arxiv-material-smoke
```

存储和 Reader 的离线验收还覆盖：完整原字节、版本不符、权限停止、错误页、gzip 解码上限、落盘失败、同版本复用、多版本共存、解析配置变化、截断、文件/索引篡改、越界符号链接及新旧 Reader 的 read_id 一致性。
