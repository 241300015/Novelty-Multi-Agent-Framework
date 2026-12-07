# arXiv 版本身份迁移验收

WSL 临时集成分支以 `f02f2ac2f7cf3a0434756f43c8501133aa2264d8` 为基线，独立移植 `b292776e6a0fc892b652b3c7f5c1ef5390f49f0f` 为 `c17c63798c73e0b79f58400530fe19473193e9aa`。两次 `git patch-id --stable` 均返回 `3e5b1513a1fe7861c4263525a12fe2440688c61e`。移植提交覆盖元数据查询与返回契约、arXiv 精确版本查询、原件稳定标识向 SourceRecord 的传递、候选组装、Validator 身份比较及版本测试。

## 离线结果

| 验证 | 实际结果 |
| --- | --- |
| 同一组历史卡片与真实读取回执 | V0 通过 0/7，迁移后 V1 通过 7/7。三类原阻断分别是题名变化挡在候选查找层 4 次、作者变化 2 次、年份变化 1 次。 |
| 边界 | 13 项控制通过，覆盖不同作品、伪造标识、同版本冲突、不可信版本链、出界引文、原件哈希及截止日等。归档中两次技术截断仍保持其上游状态。 |
| 定向测试 | 379 项通过。包含 arXiv 精确版本与原件、DOI、元数据契约、正式 Validator 入口、Builder 和 Reviewer 边界。 |
| 调用 | 模型请求与真实外部请求均为 0。历史引文继续使用原版本、原题录与原定位。通过身份门控的七张卡可进入后续 Reviewer。 |

默认工作流构建的元数据服务包含 DOI.org、Crossref 和 DataCite。需要 arXiv 版本身份时，调用方可将 `build_metadata_retrieval_service({"arxiv": {"enabled": True}})` 返回的服务传给 `DefaultEvidenceValidator(metadata_retrieval=service)`，再通过 `NoveltyWorkflowServices.validator` 注入，由调用方管理服务生命周期。应用 JSON 中的 `workflow.metadata_verification_enabled` 只控制是否启用默认元数据校验，应用配置暂未接入校验来源映射。服务的来源由显式映射定义，需并行保留 DOI 来源时应一并列入映射。独立探针用真实工厂与 `httpx.MockTransport` 验证了该接线。只提供题名时返回 `unsupported`，实际请求数为零。提供 fixture 的绑定 arXiv ID 与版本时，仅请求指定 `/abs/2607.05736v1`，合并候选保留 ID 与版本，来源记录保留版本序列和 HTML SHA-256。

## 复核命令

在临时分支工作树的仓库根目录和现有 WSL 项目 Python 环境运行。历史脚本从相邻的 `evidence-loss-diagnostics` 工作树读取；归档和真实读取记录从上一轮 `retrieval-return-count` 工作树读取。模式 `v0` 与 `v1` 分别在对应生产源码优先的独立进程执行，输出写入临时工作树的忽略目录。

```bash
git show --pretty=format: b292776e | git patch-id --stable
git show --pretty=format: c17c63798 | git patch-id --stable

PYTHONPATH=.:backend/src python -m pytest -o addopts='' -q \
  tests/test_arxiv_version_metadata.py tests/test_metadata_authenticity.py \
  tests/test_metadata_failure_codes.py tests/test_metadata_retrieval.py \
  tests/test_metadata_workflow_entry.py tests/test_doi_metadata_providers.py \
  tests/test_integrity_gates.py tests/test_evidence_builder_contracts.py \
  tests/test_validator_review_boundary.py tests/test_arxiv_web_provider.py \
  tests/test_arxiv_materials.py

current="$PWD"
history="$PWD/../retrieval-return-count"
study="$PWD/../evidence-loss-diagnostics"
out="$current/outputs/identity-migration-verification"
mkdir -p "$out"
for mode in v0 v1; do
  checkout="$current"
  if [ "$mode" = v0 ]; then checkout="$history"; fi
  (
    cd "$checkout"
    PYTHONPATH="$checkout:$checkout/backend/src:$study:$history" \
      PYTHONDONTWRITEBYTECODE=1 python "$study/scripts/evidence_loss/identity_replay.py" \
      --previous "$history" --mode "$mode" > "$out/$mode.json"
  )
done
```

两组新生成的结果与前轮已发布的 JSON 完全一致。每组排除结果字段后，卡片、Reader 坐标、K 前缀、截止日和原件哈希逐项相同。[历史回归与 13 项控制](https://github.com/241300015/Novelty-Multi-Agent-Framework/tree/2b4800f5722bc79ecba32dff5c0c1a29a2077b2e/docs/experiments/evidence-loss-repair/identity-regressions)
