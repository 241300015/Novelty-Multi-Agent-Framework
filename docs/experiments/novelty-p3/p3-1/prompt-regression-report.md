# P3.1 Track B 联合回归

**Gate 1 通过。** 联合受测代码为 `f449b6cab0b50151fd47bbca62da29f26fa717e3`。Track A 验收后，以其冻结归档 `2fe365e05d92186af455f5a6653b704f45b67263` 为第一父链，合入从 `feat/status_bar` 独立开发的 Track B 变更。该 Track A 归档所对应的受测代码为 `53619a87a6fde8a20c1549426dd058d60eedc643`。Track B 独立分支最终提交为 `177711f1052d86888d1c41ef494e9792814e92b7`。[版本和证据校验值](phase3-baseline.json)

| 验收项 | 结果 |
| --- | --- |
| P3-1B-A01 | 当前调用路径上的 20 份 Prompt、2 个已加载 Skill 及实际动态指令统一英文并采用结构化边界。保留原变量、双语检索、原文引用、输出语种和业务契约 |
| P3-1B-A02 | 核对强度、阶段与权限。用真实渲染、固定回放、选择约束、校验拒绝和绑定断言补充文本审计。保留只供历史或说明的模板 |
| P3-1B-A03 | 该联合 Git 导出上的后端全仓非实时回归零失败，前端离线回归、构建和固定业务回放通过。真实模型单独记录 |
| P3-1B-A04 | 归档记录冻结身份、脱敏有效配置、状态协议、实际展开请求与 SHA-256。归档提交与联合受测提交分开 |

[规则强度与术语核对](prompt-parity-audit.md)

## 独立定向验证

在独立提交 `d45235aa894a63f313b2a074aafaeff76097eba8` 的精确导出上，对 Prompt、Extractor、Planner、Researcher、Reviewer、Coordinator、工具、状态及模型客户端等相关模块定向回归，868 项通过，3 项历史源材料相关测试跳过，2 项实时测试排除。独立分支末次改动明确 Extractor 修复结果为含 `repairs` 字段的 JSON 对象，联合受测版另对 Extractor、持久化 PDF 阅读和读取范围执行定向复查，94 项通过。

早期回归的失败来自测试桩硬编码旧中文菜单标签，以及测试把整个带闭合标签的消息后缀当作 JSON。已仅调整这些测试的标签匹配或解析边界，保留对授权选项、工作流读取和引用、恢复以及输出字段的断言。最终版保留了主线 Coordinator 向可用客户端发送同一 Draft Schema 的能力。

## 全仓非实时回归

在 WSL Ubuntu x86_64 的 Git 精确导出中运行，清除 dotenv 影响，后端使用隔离网络命名空间。解释器为 Python 3.11.15，pytest 9.1.1、Pydantic 2.13.4、httpx 0.28.1、Python Playwright 1.62.0。

| 检查 | 通过 | 失败 | 跳过或排除 |
| --- | ---: | ---: | --- |
| 后端 `pytest -m 'not live'` | 2,456 | 0 | 3 项 Reviewer 缺旧备份原文，8 项带 live 标记排除 |
| 前端 Vitest | 10 | 0 | 0 |
| 前端 Playwright | 19 | 0 | 2 项需注册真实后端资源 |
| 前端 TypeScript 与 Vite 构建 | 通过 | 0 | Vite 报构建块大小提示 |

后端耗时 241.19 秒。8 项实时排除涉及外部检索、模型、真实 FastAPI 工作流或 OCR 等边界，由仓库 `live` 标记统一排除。前端以 Node v24.21.0、pnpm 11.24.0 和 Chrome for Testing 151.0.7922.34 运行，复用锁文件安装和 SHA-256 已核验的两个历史报告夹具。前端测试与构建运行于此前联合受测代码 `0c4d1efb988fa511dfb1f7afad853344c934fa55`，两个联合提交之间只有 Extractor Prompt 的修复输出对象文案变化，前端源码、锁文件和夹具完全一致。

```bash
PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net python -B -m pytest \
  -o addopts= -q -rs --tb=short -m 'not live'

cd frontend
pnpm install --offline --frozen-lockfile
pnpm test
# Set PLAYWRIGHT_CHROMIUM_EXECUTABLE to the locally installed Chromium.
# Clear proxy variables and enable loopback inside the namespace.
unshare --user --map-root-user --net bash -c 'ip link set lo up && pnpm test:e2e'
pnpm build
```

## 实际展开请求

五个核心 Agent 共捕获 15 次序列化 HTTP 请求。固定响应通过兼容客户端的真实序列化边界提供。使用合成论文和仓库测试材料，归档没有 HTTP 头和凭证。

| Agent | 请求 | 关键检查 |
| --- | ---: | --- |
| PointExtractor | 4 | 已读正文、原样 JSON 变量、保留中英输入和原始 Unicode |
| Planner | 1 | 独立路线输入与 Schema，尾部一条状态，版本 1 |
| Researcher | 3 | 原生工具调用和响应配对，尾部均一条状态，版本 2、5、8 |
| Reviewer | 6 | 单卡菜单与数字化 Schema、点级综合交接及阶段字段 |
| Coordinator | 1 | Draft Schema、支持 `json_schema` 客户端额外字段、中文报告输出和保留输入 |

所有已纳入的 Prompt 和 Skill 共有 140 对静态标签通过配对核对。模板变量名和次数与原版一致。校验静态作者边界，并独立核查序列化的 Assistant、Tool 和 User 角色以及工具参数 Schema。仅配置使用状态的 Planner 和 Researcher 的尾部注入 `HARNESS_STATUS_V1`；每条请求仅出现一次协议及状态。三类身份、工具定义、Prompt/Skill 文件及有效配置的哈希可由归档复查。[实际展开快照清单](rendered-prompt-snapshots/manifest.json) [脱敏有效配置](rendered-prompt-snapshots/effective-config.json)

```bash
PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B \
  docs/experiments/novelty-p3/p3-1/capture-prompt-snapshots.py \
  --source-commit <tested-source-commit> --output <empty-output-dir>
```

## Phase 2 固定轨迹

复用 `scripts/novelty_p2_replay.py` 在 Track A 和 Track B 联合版各运行四格，覆盖状态开启与关闭及旧投影开关组合。每格轨迹的三次模拟 arXiv 派发、SearchPlan、候选顺序、读取内容、成卡身份和 Validator 结果一致，每格有一张采纳卡。对模型参数、工具参数 Schema、Assistant/Tool 配对和 Tool 回执字段进行对照，回执差异仅为 `summary` 文案。按已有方法规范化运行时生成 ID、时间及英文工具说明，不要求两版 Prompt 字节相同。

另以同一历史冻结输入分别重建并全量对比 16 个前缀、7 个条件的 112 个请求。追加闭合研究以 `--check` 验证 6 个前缀下的 18 种请求形态。两个前缀检查均无模型或外部检索派发。业务比较的哈希与归一化字段见归档。[固定回放和前缀校验](rendered-prompt-snapshots/fixed-replay-proof.json)

## 云端客户端 Mock

实际配置入口运行 `scripts/novelty_p3_cloud_wire.py`，覆盖 `cloud-workflow`、`private-cloud-workflow` 两个云端 profile，捕获 6 个序列化请求。两条路径用各自实际配置，包含 Planner/Researcher 状态验证，Coordinator Schema 不向不支持的配置发送。所有响应来自 Mock HTTP，云端模型服务调用为 0。[序列化云端 Mock](rendered-prompt-snapshots/cloud-wire.json)

```bash
PYTHONPATH=backend/src:.:tests PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B \
  scripts/novelty_p3_cloud_wire.py --output <new-file>
```

## GPT-6 Luna 云端真实冒烟

在联合受测提交 `f449b6cab0b50151fd47bbca62da29f26fa717e3` 上，通过项目的 Coordinator 和 Chat Completions 客户端执行一次 OpenAI 托管的 `gpt-6-luna` 调用。使用同一个合成输入，包含英文标题和摘要、中文查新点以及明确的 `insufficient_evidence` Reviewer 输入。

服务返回的草稿通过 `ReportNarrativeDraft` 校验和报告绑定检查。请求保留标题及摘要原文，草稿使用简体中文，沿用 `NP-1` 且未填入虚构卡片 ID。结论把证据缺口限定在提供的材料，未从缺证推出检索零命中或现有技术不存在。本次覆盖 Coordinator 单节点。[云端真实调用回执](rendered-prompt-snapshots/luna-real-model-smoke.json)

API 回报 1,482 输入、111 输出，共 1,593 token。输入含 1,479 个缓存写入 token，缓存读取为 0。按 OpenAI 短上下文标准费率估算约 US$0.000241，按固定 1 USD = 7.20 CNY 约 ¥0.00173。[OpenAI GPT-6 Luna 定价](https://developers.openai.com/api/docs/models/gpt-6-luna)

这次云端调用替代初次归档中采用的本地模型冒烟结果。初次记录仍可按归档提交 `1efeef86256435b5f69f87d2b53fb56df517cba4` 追溯。

## Luna 云端状态栏复验

显式 profile 为 `config/profiles/openai-gpt6-luna.json`，受测提交为 `5b767f027899923571b02431639670a84c8e1b36`。推理走 OpenAI 托管 Chat Completions；检索返回与论文材料来自固定夹具。原工作流默认 profile 同前。

| 角色 | 云端请求 | 实际验证 |
| --- | ---: | --- |
| Planner | 1 | 生成直接前作、相似机制、相似效果三条独立路线。实际消息尾部携带一条 `HARNESS_STATUS_V1`，字段为 `progress`、`search` |
| Researcher | 5 | 使用 Planner 的真实输出完成 4 次探索决策和 1 次单篇成卡。每次消息尾部携带一条状态栏，字段为 `progress`、`search`、`evidence`。读到 2 条原文记录，生成 1 张引文绑定到夹具原文的证据卡。成卡时状态是 `evidence`，工具执行关闭 |

配置及状态栏 Mock 回归 66 项通过。77 个文件的 Git 执行位从 `100755` 还原为 `100644`，逐文件核对了内容哈希及导出后权限。[云端回执和用量](rendered-prompt-snapshots/luna-planner-researcher-live.json)

两条路径合计 14,991 token，按短上下文标准费率和固定 1 USD = 7.20 CNY 估算约 ¥0.01513。[OpenAI GPT-6 Luna 定价](https://developers.openai.com/api/docs/models/gpt-6-luna)

## Researcher 单篇成卡状态栏复验

联合受测提交为 `38fc213758fe9a0f8d532c5564dc10309e68485f`。进入逐篇成卡后，`work_scope` 标识当前文献的命名空间与 Work ID，证据区只投影该 Work 的候选和读取状态。原 `scope` 与 `progress.handoff` 仍指向同一运行、查新点、任务、尝试及 Planner 交接的任务和检索计划引用。当前 Work 的路线归属继续由成卡输入中的 `route_context` 提供。探索阶段使用原任务级状态投影。

116 项离线定向回归通过。其中三篇候选夹具覆盖不同 Work 的状态隔离、同篇重试和交接引用解析。以之前 Luna Planner 产出的计划执行两篇合成文献的云端 Researcher 冒烟，共 9 次 OpenAI Luna 请求。两条成卡请求分别只显示各自的 Work 并解析回同一原任务及计划，均返回了引文可绑定原文的证据卡。检索和材料使用固定夹具。[实际请求回执](rendered-prompt-snapshots/luna-researcher-work-scope-live.json)

共 32,098 token，按短上下文费率及 1 USD = 7.20 CNY 估算约 ¥0.03042。[OpenAI GPT-6 Luna 定价](https://developers.openai.com/api/docs/models/gpt-6-luna)
