# 跨领域实验原始归档

[按论文浏览完整版和简洁版](query-reports/README.md)，或 [下载 2.82 MB 报告压缩包](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-query-reports.zip)。

本归档保留 44 次计划运行及 6 次预算补跑在 `outputs/cross-domain/` 中的原始文件。各包使用相同的相对根目录。实验报告与归档可用物理运行 ID 对照。

每个运行目录保留论文解析与工作流产物、实际查询及 Provider 回执、终态和调用账本。`search-executions.private.jsonl` 保留已记录的执行查询与结果，`ledger/dispatch.sqlite3` 和 `ledger/raw/*.json.gz` 通过账本里的内容哈希关联模型请求、响应和用量回执。索引包保留分配、调度、共享检索状态和独立复核材料。文件名中的 `private` 是生成时的原始命名。

共 93,244 个文件，原始体积 6.42 GB，五个压缩包共 1.39 GB。实验和逐阶段用量统计见 [报告](REPORT.md)。附件可从 [GitHub 实验归档](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/tag/cross-domain-raw-2026-11-30) 单独下载。

| 分包 | 物理运行 | 文件数 | 压缩体积 |
| --- | ---: | ---: | ---: |
| [P1 Luna 首跑](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-raw-p1.tar.zst) | 17 | 34,682 | 594.17 MB |
| [P1 独立补跑](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-raw-p1-budget-recovery.tar.zst) | 6 | 15,581 | 213.72 MB |
| [P2 Luna 重复](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-raw-p2.tar.zst) | 10 | 32,848 | 405.13 MB |
| [P3 实验室模型](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-raw-p3.tar.zst) | 17 | 9,891 | 173.87 MB |
| [调度和复核索引](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/cross-domain-raw-indexes.tar.zst) | 0 | 242 | 1.87 MB |

## 校验和恢复

下载需要的分包及 [SHA256SUMS](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/SHA256SUMS)。全部下载后，在下载目录执行 `sha256sum -c SHA256SUMS`。仅下载一个分包时，可以用清单里对应的一行校验。

在 WSL 解压到空目录或实验复现目录。以下示例只恢复 P2。

```bash
mkdir -p ./restore
tar --zstd -xf cross-domain-raw-p2.tar.zst -C ./restore
```

提取后的文件清单可与 `archive-files.jsonl.zst` 对照。原始运行索引可能记录采集时的 WSL 路径，离线分析时应将根目录指向实际解压位置。

各包大小、SHA-256 和运行 ID 见 [归档清单](archive-manifest.json)。[下载逐文件清单](https://github.com/241300015/Novelty-Multi-Agent-Framework/releases/download/cross-domain-raw-2026-11-30/archive-files.jsonl.zst)。
