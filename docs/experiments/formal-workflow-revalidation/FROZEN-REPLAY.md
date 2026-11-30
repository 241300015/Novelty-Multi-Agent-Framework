# P2 与 P3 冻结回放

## 输入与边界

工作树使用正式工作流代码中的 Researcher、Reader、Builder、Validator 和 Reviewer，以当前实验分支的 P0 提交为准。候选、历史检索顺序、查新点、规划和截止日期来自 `experiment/retrieval-return-count@470da7c40117eaaa17e020bfbd9619af1c29b834`。版本核验沿用 `experiment/evidence-loss-diagnostics@2b4800f5722bc79ecba32dff5c0c1a29a2077b2e` 的离线适配器。该适配器用真实历史搜索页和带版本的 arXiv 回执分别验证作品身份及 v1 公开时间。回放涵盖 51 个唯一作品，包括两篇保有摘要、缺少历史全文的作品。历史四条作者署名修订按原提交载入，回执和原件逐一校验 SHA-256。

每个名义 K 只开放对应排序前缀，各运行使用独立存储。即使历史搜索页还有其他文献，Researcher 和 Reviewer 的读取入口也检查前缀授权。正式 Validator 通过限定在同一前缀内的离线历史版本元数据服务核验。

## 在 WSL 重建

在实验工作树根目录激活项目 Python 环境。两个历史 Git 提交需在本地对象库中。实验默认使用同级 `evidence-loss-diagnostics` worktree 的历史材料回执，并与 `470da7c4` 校验。原件和版本页面由上一轮归档提供，默认位于 `~/.local/share/novelty/archives/return-count-20261129/sha256/`，亦可通过 `NOVELTY_RETURN_COUNT_MATERIAL_ARCHIVE` 指定归档目录。

```bash
export PYTHONPATH=.:backend/src
export NOVELTY_QWEN_BASE_URL=http://127.0.0.1:11434/v1
python -m scripts.formal_revalidation.frozen prepare
python -m scripts.formal_revalidation.frozen_wire_smoke
```

[冻结清单](frozen-manifest.json)保存候选材料、计划、运行限制、提示与工具配置输入的校验结果。[名义与物理单元映射](cells.jsonl)按 `phase` 筛选。P2 有 48 个名义单元和 30 个物理单元，P3 有 12 个名义及物理单元。仅同一重复内模型可见输入和权限相同的名义单元共享物理运行。统一实际模型派发上限为每物理运行 400 次。P3 因本地模型实际 8192 上下文将 Reviewer 最大输出设为 2048，其余检索和阅读限制相同。Luna 使用正式 OpenAI 端点，Qwen 使用预先登记的本地部署。

[离线接口验证](frozen-wire-verification.json)记录实际模型客户端和正式下游经模拟 HTTP 回执验证的结果。模拟成功回执覆盖发现、独立卡片、Reviewer 单卡与查新点汇总，共 18 次模拟调用。模拟鉴权失败留下独立 401 回执。两项验证的真实模型调用均为零。

实际运行由 `scripts.formal_revalidation.schedule` 按阶段和放行记录启动。工具轨迹、来源原件及逐作品判断保存在本地受限运行目录 `outputs/formal-revalidation/frozen/`。完整模型请求和回执保存在 `outputs/formal-revalidation-ledger/private/`。公开结果使用回执、摘要和必要的证据定位。
