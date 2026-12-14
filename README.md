# 论文查新 Multi-Agent 框架

基于 LangGraph 的学术论文查新辅助系统。系统将论文解析、查新点提取、独立检索规划、候选文献召回与受控阅读、证据溯源核验、评审裁定与报告编译拆分为可审计的阶段，支持本地 `llama.cpp` / vLLM、云端 DeepSeek / 硅基流动及 OpenAI 托管 GPT-6 Luna。

> 本项目为研究原型与辅助工具，不能替代正式科技查新机构。

## 核心能力与当前架构

```text
PaperInput / PDF (MinerU，失败回退文本层 + OCR)
  ↓
PointExtractor                     持久化全文阅读 + 生成 / 语义审核 / 纠错 Harness
  ↓
Coordinator.plan                   拆分为带任务合法性门控的 ResearchTask
  ↓
SearchPlanner (FB4 默认)           单次模型调用生成 direct_precedent / similar_mechanism / similar_effect 三条独立路线
  ↓
dispatch_research_tasks            按 (novelty_point_id, task_id) 动态并发 fan-out
  ↓
TaskResearcherWorkflow             受控阅读（choice_only）+ Work-scoped 状态投影 + EvidenceCardBuilder 逐字引文绑定
  ↓
EvidenceValidator                  本地 SHA-256 / 字符范围 / 引文核验 + 可选外部元数据真实性核对
  ↓
EvidenceReviewer                   单卡受控阅读（review_support）→ 点级综合（card_choices_v3）+ 跨轮复核复用
  ↓
Gate A (validate_synthesis_input)  候选池 / 弃用池分池审计，不合法结论降级为 insufficient_evidence
  ↓
Final Evidence Sufficiency Check   数量与语义充分性检查；不足时由 Coordinator.plan_supplement 触发补检
  ↓
Coordinator.synthesize + Gate B    分点裁剪汇总 + 确定性报告组装与完整性审计
  ↓
Renderer                           基于 report-inputs.json 版本门控，零模型调用生成 default / concise 两版 Markdown
```

当前 `main` 已合入的关键工程机制：

- **FB4 独立检索路由**：`search_planner.strategy_mode` 默认 `fb4`，一次模型调用产出三条独立路线并确定性编译执行；原三档规划可通过 `legacy_tiers` 显式兼容。
- **Harness 状态与上下文管理**：默认开启 Harness 状态投影与跨轮不可变请求前缀；Researcher 制卡状态按当前 `Work` 隔离（Work-scoped status）；支持精准上下文准入控制。
- **Track B 英文 Prompt 标准化与中文输出边界**：`prompts/` 生产模板统一采用英文指令；`response_language.py` 在模型调用边界统一要求综述、比较和理由输出简体中文，同时保持检索词、题名、引句、URL/DOI 和字段枚举原样。
- **多模型与 GPT-6 Luna 适配**：默认优先本地服务，按 **本地 → 硅基流动 → 私人 DeepSeek** 受控回退（需显式人工确认）；支持通过 `config/profiles/openai-gpt6-luna.json` 接入 OpenAI 托管 `gpt-6-luna`（含严格 schema 兼容封装与缓存断点）。
- **多卡 `llama.cpp` 本地部署**：`deploy/llama-cpp/` 支持按 GPU 编号与端口并行管理多个 `DEV-4B` / `DEV-9B` 实例。
- **双版本报告与版本门控**：每次运行默认生成完整审计版 `report/<paper_id>-report.md` 与展示版 `report/<paper_id>-concise.md`，新进程可仅凭已封存目录重渲染，不额外调用模型。

## 文档导航

> [运行问题与架构讨论归档（2026-12-14）](docs/archive/runtime/2026-12-14-novelty-audit.md) 记录实跑故障、代码定位和暂停讨论的方案，仅供回溯。参考书 [李博杰《深入理解 AI Agent》中文版 v1.3](docs/reference/AI-Agents-in-Depth-zh-CN.pdf) 的[章节索引及来源](docs/reference/README.md)供后续查阅。

### 给人看

- [模型与算力部署手册](docs/deployment.md) — 实验室 RTX 2080 Ti 多卡 `llama.cpp`、SSH 隧道、AutoDL 云卡与本地视觉模型选型
- [前端与 API 使用说明](docs/frontend.md) — React 前端构建、`/api/novelty` 接口与服务启动
- [配置与 Profile 说明](config/README.md) — 配置优先级、模型切换策略、FB4 与分轮预算
- [llama.cpp 运维速查](deploy/llama-cpp/README.md) — 服务器端多卡启动/状态/停止脚本与探针

### 给 Coding Agent 看

- [AGENTS.md](AGENTS.md) — **Agent 总入口**：硬性架构不变量、代码地图、标准验证命令
- [架构与 Harness 契约](docs/agent/architecture-and-harness.md) — 工作流、FB4、Harness 状态、Gate A/B 与工作区产物
- [接口、Provider 与错误码](docs/agent/contracts-and-codes.md) — Provider 边界、Provider–Reader v1、元数据核验与错误码规则
- [运行时、模型与测试](docs/agent/runtime-and-models.md) — Profile 矩阵、Luna 适配、请求预算、Runtime Debug 与排障命令

> 历史设计稿、早期审计与阶段验收记录统一归档于 [docs/archive/](docs/archive/README.md)，不作为现行开发规范。

## 快速开始

### 1. 环境安装

使用项目既有的 `Novelty` Conda 环境：

```bash
conda activate Novelty
pip install -e ".[dev,web,browser]"
python -m playwright install chromium
```

如使用云端 API，在 `backend/.env`（已被 Git 忽略）或环境变量中配置对应密钥（`SILICONFLOW_API_KEY`、`DEEPSEEK_API_KEY`、`OPENAI_API_KEY`）；本地无鉴权服务可设 `LOCAL_VLLM_API_KEY=local`。切勿将真实密钥写入代码、配置或文档。

### 2. 离线 Demo（无网络、无模型调用）

```bash
novelty-demo --input examples/paper.json --output /tmp/novelty-result.json
```

### 3. PDF 解析（默认 MinerU，失败自动回退文本层/OCR）

```bash
python -m novelty_agent_framework.processing.cli \
  --input examples/paper-samples/MF2033k6lC.pdf \
  --output outputs
```

### 4. 运行真实工作流

使用已有 `PaperInput` 直接运行（可通过 `--profile` 切换本地 `local-dev-9b.json`、云端 `private-cloud-workflow.json` 或 `openai-gpt6-luna.json`）：

```bash
python scripts/run_full_workflow_live.py \
  --paper-json examples/paper-samples/original-b-music-generation-paper-input.json \
  --profile config/profiles/local-dev-9b.json \
  --isolated-config --max-concurrency 1 \
  --runs-root outputs/live-runs
```

或在 Python 中加载配置运行：

```python
from novelty_agent_framework.config import build_workflow, load_config
from novelty_agent_framework.schemas import PaperInput

config = load_config()
workflow = build_workflow(config)
result = workflow.run(PaperInput.model_validate(paper_data))
```

### 5. 仅凭落盘目录重渲染报告

```python
from novelty_agent_framework.tools.renderer import render_report

render_report(paper_name="paper-id", output_root="outputs")
render_report(paper_name="paper-id", output_root="outputs", template_name="concise")
```

### 6. 启动 Web 服务与前端

详见 [前端与 API 使用说明](docs/frontend.md)：

```bash
cd frontend && pnpm install --frozen-lockfile && pnpm build && cd ..
python -m novelty_agent_framework.main
```

## 测试与常用排障

```bash
# 全量离线回归
PYTHONPATH=backend/src pytest -m "not live"

# 只读检查配置（不调用模型与数据库）
PYTHONPATH=backend/src:. python scripts/inspect_config.py \
  --profile config/profiles/local-workflow.json \
  --isolated-config --entrypoint paper_input --output /tmp/novelty-config.json

# 只读排障（不输出引文与正文）
python scripts/reviewer_diagnostics.py outputs/<paper_id>
python scripts/reference_namespace_diagnostics.py outputs/<paper_id>
```

## 项目结构

```text
AGENTS.md                                # Coding Agent 总入口与架构不变量
backend/env/                             # 统一模型客户端、Luna 适配、模型切换、上下文准入与 PromptLibrary
backend/src/novelty_agent_framework/
├── agents/                              # PointExtractor、Coordinator、SearchPlanner (FB4)、Researcher、Validator、Reviewer
├── config/                              # 配置 schema、加载器、组合根与单价表
├── core/                                # Harness 状态/控制、Gate A/B、元数据核验、错误码与报告组装
├── diagnostics/                         # LLM 用量计费与浏览器预检
├── ports/                               # 可替换能力接口
├── processing/                          # MinerU / 文本层 / OCR 解析
├── prompts/                             # Track B 标准化英文 Prompt 模板
├── routers/ & services/                 # FastAPI 路由与任务服务
├── schemas/                             # Pydantic 数据契约
├── templates/markdown/                  # default / concise 报告模板
├── tools/                               # Provider、Reader、Browser、EvidenceCardBuilder、Renderer
└── workflows/                           # LangGraph 主工作流与单任务子图
config/profiles/                         # 本地、云端与 Luna Profile
deploy/llama-cpp/                        # 实验室多卡 llama.cpp 服务脚本与探针
docs/                                    # 给人看的使用手册（deployment/frontend）与给 Agent 看的规范（agent/）
examples/                                # 示例论文与 PaperInput
frontend/                                # React + Vite 前端
scripts/                                 # 运行、预检与只读排障脚本
tests/                                   # 离线与 live 测试套件
```

## 当前已知边界

- 默认仅启用 arXiv（网页通道）；ScienceDirect / Springer Nature / IEEE Xplore 默认关闭（需对应凭据）；ChinaXiv 因缺少稳定公开检索/OAI-PMH 接口暂未注册；中文文献覆盖仍有限。
- FastAPI 任务状态保存在进程内存（`InMemoryRunStore`），服务重启后 HTTP 任务查询失效（业务产物仍保存在独立目录）。
- Gate B 目前为“仅审计，不阻断”模式，审计结果写入 `integrity/gate-b.json` 并在完整报告中展示。
