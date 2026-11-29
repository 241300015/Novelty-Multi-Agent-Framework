# 四篇公开文献：真实公共元数据 API 与确定性比较

本次检查于 **2026-11-01 12:18:21 UTC**记录，使用真实 DOI.org、Crossref、DataCite Provider、`MetadataRetrievalService` 和 `compare_metadata`，没有调用模型。四篇文献的独立出版物依据和代理标注见[案例说明](README.md)及 `works.json`；标注未经人类审阅。

| Work / DOI | DOI.org 精确查询 | Crossref 精确查询 | DataCite 精确查询 → 题录回退 | 确定性比较 |
|---|---|---|---|---|
| lee2024 / `10.1371/journal.pone.0298351` | found / HTTP 200 | found / HTTP 200 | not_found / HTTP 404 → not_found / HTTP 200 | passed，findings 0 |
| colavizza2024 / `10.1371/journal.pone.0311493` | found / HTTP 200 | found / HTTP 200 | not_found / HTTP 404 → not_found / HTTP 200 | passed，findings 0 |
| galili2020 / `10.1186/s12859-020-3479-9` | found / HTTP 200 | found / HTTP 200 | not_found / HTTP 404 → not_found / HTTP 200 | passed，findings 0 |
| noor2022 / `10.7717/peerj-cs.839` | found / HTTP 200 | found / HTTP 200 | not_found / HTTP 404 → not_found / HTTP 200 | passed，findings 0 |

三来源均启用，显式 IPv4，单次 HTTP 阶段超时配置 8 秒、实例内最小间隔 0.5 秒、不自动重试。各文献发生 4 次实际 HTTP：三个精确请求以及 DataCite 的一次题录回退，共 16 次。四个 DataCite 最终状态都仅表示**该次 DataCite 查询范围内未找到**，不是 DOI 不存在或文献虚构。最终 `http_status=200` 是题录回退响应，不能抹掉精确查询的 404；两个步骤均保留在原始 `attempts`。

四篇均能由可用来源形成匹配候选，比较返回 passed；这不是对其他文献、网络出口、长期可用性的泛化结论。这里直接调用元数据服务和确定性比较函数，**没有经过实际 Evidence 文件、Validator 的整卡溯源或 Reviewer，不是完整工作流验收**。

原始结果暂存在 `/tmp/validator-real-cases-live-api-20261101.json`，文件 SHA-256 `da6cec8bb1f169da700cd9651d5d369cde179439919e1fbae92bf8926d7e6055`；含完整查询与响应，没有纳入本目录，临时目录可能清理，不能保证长期可访问。此文件保存每篇查询、来源返回、候选和比较详情；本文仅保留必要的脱敏状态。测试中观察到的 API 结果属于当时网络和服务状态。
