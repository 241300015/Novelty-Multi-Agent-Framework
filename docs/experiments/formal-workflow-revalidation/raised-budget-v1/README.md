# Reviewer 增额重跑

用户在原 P2 第二轮进行中要求提高预算并重跑。完成原两轮后，以实际记录过 Reviewer 局部预算截断的 `案例 × 原重复号` 为单位登记重跑。每个入选块重新派发 A 和 FB4 的 K=4、8、16 全部名义条件，用相同设置同时覆盖策略和 K 的配对。同一重复号内仅完整输入相同的 K 允许共享物理结果。原物理尝试、部分证据和花费全部保留。

| 上限 | 原 P2 | 增额重跑 |
| --- | ---: | ---: |
| Reviewer 单卡步骤 | 14 | 28 |
| Reviewer 单卡工具 | 12 | 24 |
| Reviewer 单卡累计读取字符 | 96,000 | 192,000 |
| 每物理单元模型调用安全上限 | 400 | 640 |

部分早期受阻单卡只耗尽了步骤。另一些同时用完了步骤、读取字符和工具，因此统一提高三个单卡上限。640 的安全总上限为实际最多 16 张卡的 448 个 Reviewer 步骤、Researcher、逐作品制卡及点级总结留出余量。记录实际是否跨过原 400 上限。点级总结回查、模型窗口、采样、证据政策、K 和冻结计划采用原 P2 设置。

每个增额单元有独立输入指纹、运行编号、私人原件目录和用量账本。增额组单独解释。P3 的本地模型与原 P2 的 Luna 子集仍使用相同正式下游基准预算。

## WSL 复算与重跑

按 [冻结回放](../FROZEN-REPLAY.md) 配置已有材料及依赖。在实际物理运行开始前，根据原矩阵的受影响块锁定 `manifest.json`、`cells.jsonl` 与 `launch-gate.json`。下列命令在同一实验工作树执行。

```sh
python3 -m scripts.formal_revalidation.raised_budget prepare --block sketch-dbh:1 --block dev-01:2
python3 -m scripts.formal_revalidation.raised_schedule run
python3 -m scripts.formal_revalidation.raised_schedule publish
```

首条命令的块参数是已观察到的示例，实际选择见清单。第二条会调用正式 Luna API，使用 `NOVELTY_FORMAL_ENV_FILE` 选定已授权的本地配置，且要求派发门哈希匹配。账本发布和独立评阅均可从已有原件复算。

`python3 -m scripts.formal_revalidation.raised_report` 用原始与增额的正式结果、账本和独立评阅复算 [逐次数据](results.csv)、[同输入配对](comparisons.csv) 及 [摘要](summary.json)。增额和原有物理运行各自生成新的模型输出，同一输入也会出现随机波动。配对保留原触顶状态、增额是否完成与证据质量。
