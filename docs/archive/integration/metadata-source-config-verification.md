# 元数据来源配置验收

## 主线与配置入口

任务 A 将通过上一轮验收的 Researcher 和 arXiv 版本身份迁移，以快进方式从 `f02f2ac2f7cf3a0434756f43c8501133aa2264d8` 整合到 `95c8f70678c764ffa0144ad7a463f9d86e02b974`。任务 B 的 `feat/metadata-source-config` 以该提交为基线。配置和运行代码提交为 `2dcac92f1781f844da5b6c5f1e8c2dcdc604dce7`，审查补强提交为 `303a723ac8bf5b5c6f41d38d581bb6d23de97f31`。本记录随同两笔提交合入主线。

typed 项目设置文件使用顶层 `workflow.metadata_sources`，typed profile 使用 `project.workflow.metadata_sources`。旧 Mapping 入口使用顶层 `workflow`，并在构造服务前校验最终映射。配置值只传到工作流，运行时按次创建和关闭自有服务。

| 最终值或运行模式 | 实际含义 |
| --- | --- |
| 省略或 `null` | 使用 DOI.org、Crossref、DataCite、arXiv 四源。 |
| 显式来源映射 | 按各来源的布尔型 `enabled` 选取来源。例如只配置 `"arxiv": {"enabled": true}` 时只创建 arXiv。 |
| 空映射、全禁用或启用未知来源 | 配置加载给出明确错误。直接构造工作流的初始化异常按既有分类记录。 |
| 禁用自动核验 | 本次不创建自有服务，启动记录为 `configuration_disabled`。 |
| 调用方注入 Validator | 优先使用注入对象，由调用方管理其生命周期。启动记录为 `provided_validator`。 |

profile 和 overrides 继续深合并对象。已有显式键可以用 `enabled: false` 关闭。要从缺省四源中保留任意子集，可直接列出需要启用的来源。把整个字段设为 `null` 恢复四源，空对象在已有映射之上会保留继承键。

默认项目设置示例明示 `metadata_sources: null`。若要从显式对象开始编辑，下面的调用使用同一组四源。 [可选 JSON 示例](../../backend/src/novelty_agent_framework/config/profiles/metadata-arxiv-with-doi.json)

```python
from novelty_agent_framework.config.loader import load_application_config

config = load_application_config(
    profile_path="backend/src/novelty_agent_framework/config/profiles/metadata-arxiv-with-doi.json"
)
```

## 按绑定标识核验

- 无 DOI 且有可信 arXiv 作品 ID 与明确版本时，先查询该版本的摘要页。精确来源返回候选即送往既有 Validator 比较，在这种情况下无需题名查询。精确查询未命中或不可用时，其他已启用来源按各自规则处理。
- 带 DOI 的核验保留既有 DOI 查询能力。若题录没有可信的 arXiv 版本，arXiv 不发请求。此时 Crossref 和 DataCite 仍可提供原有题名检索。
- arXiv 精确核验使用版本化摘要页与提交历史。历史材料身份、版本题录和引文坐标保留。重定向不会触发对未固定版本的页面访问。身份判断仍由原 Validator 负责。

配置快照记录最终设置、哈希和字段来源，并使用现有脱敏。运行启动清单 `metadata-service-startup.json` 的 `source_ids` 记录实际创建的来源，单次证据核验的查询回执可核对该条使用了哪些来源。关闭自动核验、启动失败和提供 Validator 均由现有启动模式区分。arXiv 的核验与检索共用已有进程级 Web 限流。核验会话在首次精确版本请求时登记间隔，初始化不等待共享请求锁。生效间隔取已登记间隔的最大值。三种入口记录快照时均使用同一份配置脱敏规则，原始选项只传给本次服务。

## 验收范围

Ubuntu WSL 在最终代码提交 `303a723a` 上执行定向回归，488 项通过。真实项目配置与应用入口用 MockTransport 运行了四种情形，覆盖省略、`null`、显式只启用 arXiv 和显式禁用 arXiv。省略与 `null` 的启动记录列出四源。对没有 DOI 的已绑定文献，元数据查询只发出一次 `/abs/2607.05736v1`，同时核对首版题名、作者、日期、引文位置及后续版本存在的事实。显式禁用时，元数据使用配置的 Crossref，检索与原件读取仍由各自的 Provider 配置控制。规范化 schema、字段来源和脱敏，以及成功、失败、取消、部分初始化失败的关闭路径均纳入离线覆盖。

在工作树的项目 Python 环境复核：

```bash
export PYTHONPATH=.:backend/src
python -m pytest -o addopts='' -q -m 'not live' tests/test_{config_loader,configuration_startup,experiment_config,metadata_workflow_entry,metadata_retrieval,arxiv_version_metadata,metadata_application_roundtrip,metadata_authenticity,metadata_failure_codes,doi_metadata_providers,arxiv_web_provider,arxiv_web_limits,validator_review_boundary,evidence_builder_contracts,researcher_card_selection_integration,report_adoption,report_binding,runtime_artifacts}.py
```

新增真实 Provider 请求与模型调用均为 0。实测结果反映配置接线、来源调度、原件绑定和服务生命周期。上下文探索工作树为 `e5cc5f10b`。
