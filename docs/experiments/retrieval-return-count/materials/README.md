# 历史材料与读取坐标

材料全集由固定提交中的四题、A/FB4、Luna 第一次规划、自然停止的候选并集决定。每个 arXiv ID 取得明确指向 v1 的摘要页，以当前页提交历史中选中的版本标签、对应 PDF 链接及 ID 核对版本、首次公开日和可用范围。与原搜索页展示时间无关。每个文献保留全部适用查新截止日。HTML 需有论文 article 和同论文 v1 导航，PDF 需有 v1 首页标记，或仅存在一个版本且首页起始题名匹配。哈希正确但无法核实历史版本的全文仍保留收据，正文不进入对照。

原件先复用前轮引文实验可核验的同一请求和内容，然后再访问缺失的 arXiv 版本 URL。一次性材料取得量以 `summary.json` 的 `request_counts` 和 `bytes_by_origin` 区分新请求与既有收据，包括 HTTP 失败。论文拥有一份摘要与固定的主文 HTML 或 PDF。HTML 实验范围包括正文、表格文本、方程的文本表示、图注及 alt 文本。另需下载的图像二进制未纳入冻结范围，依赖图像独立像素判断的项目保留未知。PDF 采用正式 Reader 对该原件的常规处理。未经实际读取的区域不作为已阅读证据。

`index.json` 给出逐项材料状态、收据、日期、标识及版本证据。`receipts/` 以精确请求 URL 的 SHA-256 索引，成功回执含实际响应字节 SHA-256。`reader-verification.json` 记录使用当前项目的 LocalMaterialReader 对每个可用原件离线解析的状态、解析器配置摘要、输出文本哈希、可读字符数与范围哈希。HTML 以 XPath、PDF 以页号定位，阅读片段的 Unicode 字符起止使用左闭右开区间。正式运行只注册当次 K 范围中的选定版本，并单独记录实际读过哪些片段。

## 复现

从工作树根使用已安装项目依赖的 Python，将当前工作树的 `backend/src` 加入 PYTHONPATH。原始 HTTP 字节按 SHA-256 持久归档于 WSL 的 `~/.local/share/novelty/archives/return-count-20261129/sha256`，可由 `NOVELTY_RETURN_COUNT_MATERIAL_ARCHIVE` 指向复制后的同内容目录。前次采集的内容缓存位于 `~/.cache/novelty-citation-study-v1`，可用 `NOVELTY_CT_BODY_CACHE` 指定。实验逻辑不需要从历史分支导入 Python。仅共享实验包时，可按 URL 重新下载，内容发生变化时校验将报出不一致。

```bash
export PYTHONPATH="$PWD:$PWD/backend/src"
python scripts/return_count/material_prepare.py              # 已有归档的离线冻结与完整性复核
python scripts/return_count/material_prepare.py --online     # 仅需补取缺失内容时使用
python scripts/return_count/materials.py                    # 正式 Reader 的独立离线解析核验
```
