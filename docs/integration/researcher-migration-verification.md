# Researcher 临时集成验收

在 Ubuntu WSL 使用单一临时分支 `integration/researcher-migration-temp`。生产基线为 `f02f2ac2f7cf3a0434756f43c8501133aa2264d8`。补丁按身份、组件、工作流拆分，便于分别评审与回退。按固定 Git 提交核对的已有能力与历史实验见[基线审计](researcher-migration-audit.md)。

## 移植边界

| 项目 | 实际来源和接线 |
| --- | --- |
| arXiv 身份 | `b292776e6a0fc892b652b3c7f5c1ef5390f49f0f` 移植为 `c17c63798c73e0b79f58400530fe19473193e9aa`。正式 Validator 默认使用 DOI.org、Crossref、DataCite；需要 arXiv 精确版本核验时可通过现有服务对象接口显式注入。应用 JSON 尚无这个来源映射开关。 |
| Researcher | 来源为 `832f9a9aac0a4aa4fa4d3c7945e230156b8969f3` 的逐作品组件及阶段交接。当前 `build_workflow` 的受控 Researcher 实际进入新路径，文本和原生动作菜单都适用。动作菜单结束后，可信读取进入逐作品制卡。非受控配置依然使用原有自由工具与最终草稿契约。 |
| 下游交接 | `TaskResearchResult` 携带实际读取、候选审计和 `card_generation_audit`。Builder 从本次选项写入原文、来源及范围。工作流继续处理原有补检权限、后置全文获取、Validator 和 Reviewer。 |

组件移植提交为 `369b4c94b4685f4f352e1435b0ada34d93d9f326`，覆盖 `core/research_card_harness.py`、证据 Builder、制卡 schema 与提示。后续提交 `0f2ff1822fb8e32f294fd887c25b4d24c78a188a` 复核了通用及 Luna 兼容客户端的严格对象序列化，并区分派发前阻止和发送后的失败。工作流接线提交为 `e6ee2f644ed55ff89004fbeced5387fdaa380019`，覆盖 `workflows/research_task.py`、动作菜单及其受控交接、提示登记、任务结果审计和正式入口回放。

逐作品逻辑调用上界为 2N，其中 N 是进入制卡的作品数。每篇可进行一次首次选择和一次纠正。所有作品消耗同一个运行预算。无原文选项的作品会留档并跳过模型调用。预算阻止派发的作品记录为未执行。回执可追溯已归档的阶段；尚未持久化的局部卡无独立恢复接口。客户端的物理请求数依其现有传输策略计量。

## 离线验证

身份补丁的 379 项相关测试、七张历史卡和 13 项控制见[独立身份验收](arxiv-version-identity-verification.md)。整合后复跑的两份结果与历史归档逐字段一致。七张卡在同一材料上通过了 Validator，后续采用情况由 Reviewer 裁定。

正式入口使用冻结工具回执和确定性的模型替身。测试验证检索、Reader、逐作品选项、后置原件获取和 Reviewer 原文范围；也验证重句坐标、跨作品与过期选项、明确不产卡、单篇失败、预算未派发和取消后的归档边界。离线配置覆盖文本动作模式、原生菜单模式及原有兼容模式。

最终聚焦回归 539 项通过。以下为 WSL 实际运行命令，使用工作区已有的项目 Python 环境。

```bash
export PYTHONPATH=.:backend/src
python -m pytest -o addopts='' -q tests/test_{researcher_card_selection_integration,research_card_harness,task_researcher_workflow,research_reading_policy,database_search_harness_integration,reader_tool_call_harness_integration,tool_call_harness,evidence_checkpoint,evidence_builder_contracts,evidence_card_builder,full_text_record_reader,integrity_gates,novelty_point_reviewer,report_adoption,report_binding,search_plan_expression,gpt6_luna_compat,experiment_config,arxiv_version_metadata,metadata_authenticity,metadata_failure_codes,metadata_retrieval,metadata_workflow_entry,doi_metadata_providers}.py
```

`PYTHONPATH=.:backend/src python -m pytest -o addopts='' -q -m 'not live' tests` 完整运行后，2394 项通过，5 项跳过，8 项 live 测试未选入。

逐作品 Builder 拒绝和对应作品从 `card_generation_audit` 及 `execution_failures` 追溯。旧草稿字段 `card_build_rejections` 继续描述非受控路径上的混源草稿。

新 Luna 请求数为 0。本轮验收证明接线及证据边界，实际质量、时延及费用变化需由另行授权的真实对照测量。
