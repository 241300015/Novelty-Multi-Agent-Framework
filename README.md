# 论文查新 Multi-Agent 框架（`experiment/agent-refactor` 分支）

基于 LangGraph 的学术论文查新辅助系统。本分支（`experiment/agent-refactor`）在保留现有 `legacy` 工作流为默认路径的前提下，实现了**可选启用的标准 Agent 架构（Standard Agent Loop）**与配套的轨迹回放、权限校验、上下文整理和配对评测体系。

> **分支状态：试用（Trial / Opt-in Only），默认仍运行 `legacy` 流程，尚未批准作为默认版本发布。** 详细验收与配对试验结论见 [标准 Agent 实施与验收](docs/agent-refactor/README.md)。

## 双模式架构概览

```text
PaperInput / PDF (MinerU，失败回退文本层 + OCR)
  ↓
外层 LangGraph 工作流（legacy 与 standard 共享规划屏障、并发汇合、补检与门控）
  ├─ PointExtractor       legacy: 受控生成/审核 Harness  | standard: core/standard_extractor.py
  ├─ SearchPlanner        单次规划（三概念组自动触发 FB4 条件检索）
  ├─ TaskResearcher       legacy: choice_only 受控菜单   | standard: core/standard_loop.py（原生工具 + 按需 Skill）
  ├─ EvidenceValidator    本地 SHA-256 / 引文核验 + 外部元数据与首版发表时间校验
  ├─ EvidenceReviewer     legacy: controlled_reading     | standard: agents/reviewer_standard.py
  ├─ Gate A + 充分性检查   候选/弃用分池审计，不足时触发 Coordinator.plan_supplement
  ├─ Coordinator 汇总      standard 支持超窗按完整查新点分拆（report_partition）
  └─ 发布核验 + Renderer   核对用量结算、采用回执与 report-inputs.json 版本门控 → default / concise Markdown
```

本分支核心实验机制：

- **双模式配置分离**：通过部署 Profile（`--profile`）与角色 Profile（`--agent-profile`，如 `agent-standard.json`、`agent-researcher.json`、`agent-status.json`、`agent-compression.json`）独立切换角色模式；旧菜单/旧检查点与标准契约冲突在启动时直接拒绝。
- **System-first 协议与来源标注**：标准模式仅首条为 `system`，原生 `tools` 保持配对；运行时状态与纠错作为标源 `user` 上下文附加（状态默认关闭）。
- **证据回执与发布时间校验**：围绕已签发阅读片段与活跃回执提交/修订/撤回卡片；报告派发与发布前逐次复核材料授权与回执；arXiv Atom 日期标为首次提交并规范化比较 arXiv DOI。
- **不可变轨迹、断点恢复与上下文整理**：加锁轨迹写入与只读回放（`scripts/replay_trajectory.py`）、撤权断点隔离、多轮按完整工具组压缩、以及综合阶段超窗按完整查新点分拆。
- **无条件预算执法**：即使关闭 `runtime_debug`，模型调用、物理请求、token（`max_run_model_tokens`）、费用（`max_run_model_cost_rmb`）与墙钟时限（`max_run_seconds`）仍强制生效；传输前本地失败不扣 API 额度。

## 文档导航

### 给人看

- [标准 Agent 实施与验收总览](docs/agent-refactor/README.md) — 本分支设计取舍、分批进度与配对试验结论
- [试用、核查与回退操作手册](docs/agent-refactor/operation.md) — 角色 Profile 选择、合成冒烟、回放与回退步骤
- [前端与 API 使用说明](docs/frontend.md) — React 前端构建、`/api/novelty` 接口与服务启动
- [配置与预算说明](config/README.md) — Profile 优先级、运行级 token/费用/时限预算与回退策略

### 给 Coding Agent 看

- [AGENTS.md](AGENTS.md) — **本分支 Agent 总入口**：双模式硬性不变量、代码地图与验证命令
- [双模式与标准 Agent 架构](docs/agent/architecture-and-harness.md) — Standard Loop、消息协议、回执、轨迹、压缩与门控
- [接口、检索与错误码](docs/agent/contracts-and-codes.md) — Provider、条件 FB4、Reader 嵌套地址、元数据/时间校验与错误码
- [运行时、Profile、预算与评测](docs/agent/runtime-and-models.md) — 双层 Profile、无条件预算结算、配对评测与命令速查

> 历史设计稿与早期单点文档已归档于 [docs/archive/](docs/archive/README.md)，不作为现行规范。

## 快速开始

### 1. 环境安装

```bash
conda activate Novelty
pip install -e ".[dev,web,browser]"
python -m playwright install chromium
```

### 2. 配置预检（零模型、零网络）

```bash
export PYTHONPATH=backend/src:.
python scripts/inspect_config.py   --isolated-config --profile config/profiles/openai-gpt6-luna.json   --agent-profile config/profiles/agent-standard.json   --entrypoint paper_input --output outputs/refactor/inspect-standard.json
```

### 3. 离线全量回归

```bash
PYTHON_DOTENV_DISABLED=1 python -m pytest -o addopts= -q -rs
```

### 4. 离线 Demo 与 Web 服务

```bash
# 离线 Demo
novelty-demo --input examples/paper.json --output /tmp/novelty-result.json

# 启动 FastAPI + 前端（详见 docs/frontend.md）
cd frontend && pnpm install --frozen-lockfile && pnpm build && cd ..
python -m novelty_agent_framework.main
```
