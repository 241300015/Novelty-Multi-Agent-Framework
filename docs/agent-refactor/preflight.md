# 启动前核对模型与预算

在工作树根目录运行下面的命令。脚本只校验本地配置，不发模型或数据库请求。替换入口和 profile 可比较不同运行条件。凭据通过进程环境或项目已配置的环境文件提供，避免写入命令或报告。

## 独立 user 状态启用后的复核

`c6246bd42` 按下面七个入口、四份角色配置重新核对。隔离配置覆盖，凭据存在性从工作树配置核实。84 份摘要只保留配置散列与问题代码，位于 `outputs/refactor/preflight/configured-c6246bd42/`。先前禁用环境文件的对照组均报缺少凭据，另存于 `verified-c6246bd42/`。

| 部署 | 静态通过 | 限制 |
|---|---:|---|
| GPT | 28/28 | 可显式追加状态。未验证独立状态替换 |
| DEV-4B | 21/28 | 七个状态组均因 `chat_status_unverified` 拒绝。其他配置能启动，长文提取实测仍失败 |
| DEV-9B | 0/28 | 缺少部署能力及计数证据。状态组另缺位置验证 |

下面早期数字按当时的消息布局保留。

```bash
PYTHONPATH=backend/src:. python scripts/inspect_config.py \
  --isolated-config --profile config/profiles/local-workflow.json \
  --entrypoint paper_input --output outputs/refactor/preflight/paper.json
```

`--isolated-config` 忽略环境对配置值的覆盖，凭据存在性仍按进程环境检查。退出码为 0 表示本次预检没有错误。请同时查看警告、`execution_audit` 中的未覆盖项和在线探测结果。实际入口还可覆盖配置，例如完整 PDF 实验将总轮数固定为 1。最终值以本次启动快照为准。

## 各入口

| 检查参数 | 模型范围 | 额度边界 |
|---|---|---|
| `single_task` | 仅 Researcher | 诊断脚本创建管理器，无补检回边和 Validator 网络阶段 |
| `paper_input` | 提点、Coordinator、Planner、Researcher、Reviewer | 图启动前的参考初始化不计入图中额度 |
| `standard_full_workflow` | 同上 | 只表示图工厂。由外层入口包装时保留已覆盖全部图角色的外层快照 |
| `full_workflow` | 图角色、配置的标题模型，以及显式开启的 OCR 模型 | 解析和参考初始化先于图管理器。实验快照另存本次 PDF 输入 |
| `full_workflow_resume` | 图角色仍通过预检。实验加载成功后用已有查新点替换提点器，标在 `planned_use` | 复用的 PaperInput、查新点、初始化记录按原字节冻结。跳过解析和初始化 |
| `web_paper_input`、`web_pdf` | 后者额外包含启用的 PDF 处理角色 | 服务实际启动名为 `workflow_service`。独立的 Web 费用约束以该次 `runtime_controls` 为准 |

`roles` 给出初始别名、模型 ID、服务地址、配置窗口、准入模式和需单独确认的候选切换顺序。处理角色只在相应路径出现。候选地址可按别名查同份 `effective_config.models`。服务地址去除用户信息、查询串和片段，使用含这些字段的部署需要另行提供原配置。不要将凭据放入路径。`researcher_registry` 是装配清单，补检权限和每轮实际发送的定义要查相应轨迹。离线检查既不授权切换，也不推断后端支持的协议。

## 限额怎么读

- `configured` 是配置值。`owner` 是在所列 `scope` 内执行检查的对象。值为 null 时该入口不适用、未启用或缺少接线依据，不得把该值当作有效上限。自定义入口、外部注入的工具和没有传播运行上下文的调用需额外核验。
- 默认 `max_rounds=2` 含首轮，最多补检一次。图按 `NoveltyWorkflow._plan_supplement` 和回边条件共同约束。
- 默认 `max_model_calls=210` 由当前 `RuntimeArtifactManager.record_model_call` 在 START 预留。实际派发、已知用量和费用需另行对账。PDF 处理不在该管理器范围内。
- 默认物理请求额度 48 按阶段执行和并发子任务分别计算。调研与 Validator 分别覆盖为 16、40。可另设整次运行、阶段名和来源的累计上限。标准网页读取需显式选择直连静态 HTML，预检拒绝无法逐次计量的 Playwright。计入范围及来源键见[工具请求预算](../agent/runtime-and-models.md)。
- Web 服务仅在设置 `NOVELTY_RUN_MODEL_BUDGET_RMB` 时安装 `RunModelBudget`。它在图外也可约束处理模型的费用预留和可选尝试次数。独立检查脚本没有服务实例，故不声明这两项生效。只设置尝试次数不会激活该账本。

## 如何核验

正式运行的启动目录包含带摘要校验的 `execution-audit.json` 和 `manifest.json`。使用 `verify_startup_snapshot(directory)` 可核对存档文件及审计副本的一致性。复用启动记录时，额外检查角色范围与运行限制。缺少完整图角色的旧单任务快照不能用于图工厂。摘要校验用于发现文件变化，不提供第三方签名。

```bash
PYTHONPATH=backend/src:. python -m pytest \
  tests/test_execution_audit.py tests/test_configuration_startup.py \
  tests/test_standard_full_entrypoints.py tests/test_provider_budget_scopes.py
```

2026-12-04 使用合成凭据，对表中七个入口分别检查三份本地可用配置。21 份清单均无预检错误，终端输出的审计对象与写入文件一致。各配置的 Researcher 初始模型和管理器上限如下。

| profile | 模型 ID | 模型尝试上限 |
|---|---|---:|
| `local-workflow` | `qwen2.5-7b-instruct` | 210 |
| `local-dev-4b` | `DEV-4B` | 210 |
| `openai-gpt6-luna` | `gpt-6-luna` | 320 |

21 份清单均出现 `context_input_not_preflighted`。该警告说明至少一个活动角色缺少精确输入计数和不可用时拒绝的组合。配置窗口值本身不能证明请求已通过精确准入。合成凭据只用于检查配置映射，真实模型和检索结果另行记录。


## 标准模式的窗口检查

在代码冻结到 `530a2daa9` 后，沿用脚本的加载、冻结和校验函数复核全部七个入口。三份部署各搭配四份角色配置，共 84 份清单，保存在本树 `outputs/refactor/preflight/verified-530a2daa9/`。配置值采用隔离模式，按各部署指定的变量核实凭据存在性。没有在这一步向模型发请求。

| 部署 | 通过静态检查 | 警告或拒绝原因 |
|---|---:|---|
| GPT | 28/28 | 纯文本窗口估算。只切换 Researcher 时另有六个入口含旧角色计量警告 |
| DEV-4B | 28/28 | 同类估算与旧角色警告。另有七个整理组合必须保留旧前缀。22:06 已恢复连接，摘录后调用的限制见[部署复测](model-check.md) |
| DEV-9B | 0/28 | 缺少已核验 Chat、工具选择和准入计数依据。状态组另缺位置验证。保留拒绝 |

2026-12-04 用 GPT 部署搭配四份角色配置，各跑 `single_task`、`paper_input`、`full_workflow`、`web_paper_input`、`web_pdf` 五个入口。20 份清单均无错误。共 68 条 `standard_text_estimate`。只切换 Researcher 时，除单任务外的四个入口还有 `context_input_not_preflighted`，其余角色沿用旧检查。清单位于本树 `outputs/refactor/preflight/final/`。这是配置核对，完整运行结果另见[验收记录](acceptance.md)。

上面的 21 份清单记录旧角色基线。标准模式的启动清单按角色显示实际的强制准入方式。使用项目声明的纯文本上界时会给出 `standard_text_estimate` 警告。计量策略、校准偏差及历史整理的限制见[标准请求的窗口准入与历史整理](context-admission.md)。
