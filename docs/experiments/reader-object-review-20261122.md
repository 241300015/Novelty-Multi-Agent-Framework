# DeepSeekMath 图表对象定位验收

arXiv 2402.03300v1，输入为已保存的 HTML 和 PDF。Reader 通过 lxml 定位原始 HTML 容器，PDF 使用 PyMuPDF Layout 1.28.2 生成版面框，结合页内图形补齐边缘。位置信息写入按摘要校验的不可变对象索引。带索引的全文 handle 固定原件、文本和对象索引；旧句柄可继续读文本。

通过正式 ResearcherToolRegistry 调用 open → read 正文（object_refs）→ read(handle, object_id)。对象读取返回 located 及原文件中的位置。每份对象 trace 含以上调用和新实例回查的真实请求与可见结果，完整顺序见同目录的 html-complete-trace.json 和 pdf-complete-trace.json。另在独立 Python 进程读回四个旧句柄和对象 ID，返回完全一致。

产物根目录为 outputs/reader-objects-20261122/。

| 格式 | 对象 | 原件独立核验 | 对象 trace |
| --- | --- | --- | --- |
| HTML | Figure 2 | XPath 唯一命中容器 S2.F2，核对 figcaption | html-figure-2.json |
| HTML | Table 2 | XPath 唯一命中容器 S2.T2，核对 figcaption | html-table-2.json |
| PDF | Figure 2 | 第 5 页；覆盖 3 个图像及完整矢量线簇，保存 figure-2-pdf.png | pdf-figure-2.json |
| PDF | Table 2 | 第 8 页；覆盖 8 条通栏表线，核对表内模型名及数值，保存 table-2-pdf.png | pdf-table-2.json |

PDF 框以未旋转页面左上角为原点，单位 point。对象读取交付位置；裁剪图用于验收。跨页位置可由 locations 数组表达，本期 PDF 检测按页登记。版面识别和图题关联可能遗漏对象或缺少标签。

独立审查共三轮。第 1 轮提出并修复图形裁边、HTML 空白块误报、无图题数据表遗漏和重复布局推理。第 2 轮发现同一范围超过 16 个对象时的可达性问题，已增加绑定原句柄和区间的对象续页游标。第 3 轮独立复核 8 项对象测试通过，33 个匿名表按 16/16/1 分页，末项可回查。最终相关回归 199 项通过；git diff --check 通过。
