# 前端与 API 使用说明

当前 Web 端采用 React + Vite（位于 `frontend/`），后端通过 FastAPI 暴露 `/api/novelty/*` 接口并在 `frontend/dist` 存在时直接托管静态资源。

> 前端自身依赖与开发细节另见 [frontend/README.md](../frontend/README.md)。

## 1. 架构与调用链

```text
frontend/src/api/client.ts
  → POST /api/novelty/runs/files（PDF）或 POST /api/novelty/runs（PaperInput JSON）
  → backend/src/novelty_agent_framework/routers/runs.py（BackgroundTasks 异步发起）
  → services/NoveltyWorkflowService
  → processing/DefaultPaperProcessor（仅 PDF 入口）
  → workflows/NoveltyWorkflow（LangGraph 并发执行）
  → 落盘证据、审查结果、结构化报告与 Markdown
```

- 任务状态与报告路径保存在 `services/jobs.py` 的 `InMemoryRunStore`（进程内存），服务重启后 HTTP 任务记录失效，但业务产物仍保留在独立目录中。
- 前端轮询真实 `progress.stage` 与 `progress.round`；报告预览与下载读取同一份落盘 Markdown。

## 2. API 接口清单

| 方法与路径 | 说明 |
| --- | --- |
| `GET /api/novelty/health` | 工作流就绪状态；初始化失败返回 `degraded` |
| `POST /api/novelty/runs` | 提交 `PaperInput` JSON，返回 `202` 与 `RunSnapshot` |
| `POST /api/novelty/runs/files` | 上传单个 multipart `paper` PDF（默认上限 30 MiB），返回 `202` 与 `RunSnapshot` |
| `GET /api/novelty/runs/{task_id}` | 查询任务状态（`queued` / `running` / `succeeded` / `failed`）、进度与报告地址 |
| `GET /api/novelty/runs/{task_id}/report` | 获取 Markdown 报告（`disposition=inline` 或 `attachment`） |
| `GET /api/novelty/report-artifacts/{resource_id}` | 查询独立恢复报告资源 |

## 3. 构建与启动

```bash
conda activate Novelty
python -m pip install -e ".[web,dev]"
cd frontend && pnpm install --frozen-lockfile && pnpm build && cd ..
python -m novelty_agent_framework.main
```

常用环境变量：`NOVELTY_HOST` / `NOVELTY_PORT`（默认 `0.0.0.0:8010`）、`NOVELTY_RUNS_ROOT`（默认 `outputs/web-runs`）、`NOVELTY_MAX_UPLOAD_MB`（默认 `30`）、`NOVELTY_FRONTEND_DIST`（默认 `frontend/dist`）、`NOVELTY_EXPERIMENT_PROFILE`、`NOVELTY_AGENT_PROFILE`。

## 4. 验证命令

```bash
python -m pytest tests/test_api.py tests/test_workflow.py tests/test_workflow_reviewer.py
cd frontend && pnpm test && pnpm build
```
