# arXiv 作品身份与材料版本回归

最终名义映射包含 7 次经核对的身份误排除，涉及 3 篇作品。以本机保存的同一批证据卡、Reader 回执、SourceStore 制品、截止日及原始检索结果对照两个 Validator 版本。V0 的 7 次阻断均可复现。V1 的 7 张卡均通过身份和本地证据校验，可交给 Reviewer。此处没有执行 Reviewer。

| 作品 | 数量 | V0 失败位置 | V1 处理与日期 |
| --- | ---: | --- | --- |
| `2203.10983` | 4 | 冻结元数据适配器用题名匹配，外部 v2 改题名后候选未返回 | 按绑定 arXiv ID 返回已核验的 v2 候选，保存题名差异。引用仍指向 2022-03-21 的 v1，核验所用外部 v2 观察日期为 2022-03-26。 |
| `1905.02793` | 2 | 找到候选后，比较器按作者表拒绝 v1 的七位作者与 v2 的八位作者 | 核验同一作品的两个版本并保留署名变化。引用仍指向 2019-05-07 的 v1，v2 为 2019-05-09。 |
| `2010.05337` | 1 | 找到候选后，比较器将 v1 题录的 2020 与 v3 搜索展示的 2021 判为身份冲突 | 核验 2020-10-11 的 v1 和 2021-08-02 的 v3，保存外部展示年差异。该行只涵盖 DistDGL 第一次运行的 Validator 层。 |

两次涉及 Sketch-DBH 的身份复算来自原任务的技术截断结果，其余五次原任务有正常终态。最终映射之外另有一次旧材料预跑拒绝。冻结 V1 适配器按许可前缀找候选，核对原始检索 HTML 与 JSON 收据的 Git blob、解压 HTML、版本标签、题名及作者；独立 arXiv 首版详情页核对页面选择、版本序列与提交日期。62 个案例策略候选曝光共涉及 51 篇论文。11 次搜索页面展示日符合原 UTC 提交时间在美国东部时区的日期，51 次与 UTC 日相同。版本链和截止日比较继续使用已冻结的 UTC 日期。展示年份单独留在原题录中。

13 个附加控制涵盖外部不同标识、本地绑定冲突、模型文字中的标识、同版作者冲突、缺失与不可信版本收据、引文篡改、越出实际阅读窗口、工作范围和日期、原件哈希。正式 Validator 范围和实验回放额外核验的 Reader／截止日规则在 JSON 中分层记录。与现有 DOI、姓名格式规范化等相关的 115 个离线测试通过。

## 复跑

使用 Ubuntu WSL 和项目 Python，从本实验工作树运行下列命令。候选收据依赖基线仓库的历史 Git 对象，私有精确输入仍在上一轮工作树，arXiv 首版元数据位于原有内容哈希缓存。

```bash
PYTHONPATH=.:backend/src python scripts/evidence_loss/identity_replay.py --preflight
PYTHONPATH=.:backend/src python -m pytest -q tests/test_metadata_authenticity.py tests/test_metadata_failure_codes.py tests/test_metadata_retrieval.py tests/test_integrity_gates.py tests/test_return_count_adjudication.py
```

命令用独立 Python 进程从锁定的 `470da7c4` 历史工作树导入 V0，再从当前工作树导入 V1。在每组内检查相同原始输入哈希、材料版本和实际引用范围。公开结果保留这些指纹及版本收据位置；精确 Reader 文本留在本机原件仓储。公开的脱敏摘要可以核对结果与定位，精确回放需要哈希匹配的原始材料。

[V0 结果](v0-validator.json) · [V1 与控制结果](v1-validator.json) · [候选元数据回执核验](candidate-receipt-preflight.json)
