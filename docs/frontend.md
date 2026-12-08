# 前端与 API 使用说明

当前 Web 端采用 React + Vite（位于 `frontend/`），后端通过 FastAPI 暴露 `/api/novelty/*` 接口并在 `frontend/dist` 存在时直接托管静态资源。

> 前端自身依赖与开发细节另见 [frontend/README.md](../frontend/README.md)。

---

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

- 任务状态与报告路径保存在 `services/jobs.py` 的 `InMemoryRunStore`（进程内存），**服务重启后 HTTP 任务记录失效**，但业务产物仍保留在独立运行目录中。
- 前端轮询真实 `progress.stage` 与 `progress.round`（补检轮次）；最终报告预览与下载读取同一份落盘 Markdown。
- 独立恢复报告由 `services/report_resources.py` 通过 `/api/novelty/report-artifacts` 提供。

---

## 2. API 接口清单

前缀 `/api/novelty`，由 `main.create_app` 注册：

| 方法与路径 | 说明 |
| --- | --- |
| `GET /api/novelty/health` | 检查工作流就绪状态；初始化失败返回 `degraded` |
| `POST /api/novelty/runs` | 提交 `PaperInput` JSON，返回 `202` 与 `RunSnapshot` |
| `POST /api/novelty/runs/files` | 上传单个 multipart `paper` PDF（默认上限 30 MiB），返回 `202` 与 `RunSnapshot` |
| `GET /api/novelty/runs/{task_id}` | 查询任务状态（`queued` / `running` / `succeeded` / `failed`）、阶段进度、纠错计数与报告地址；支持 `?view=reader` 精简返回 |
| `POST /api/novelty/runs/{task_id}/model-switch` | 提交付费模型切换审批决定（`request_id`、`allowed`） |
| `GET /api/novelty/runs/{task_id}/corrections` | 查询任务运行期/终态自动纠错索引 |
| `GET /api/novelty/runs/{task_id}/report` | 获取 Markdown 报告；支持 `disposition=inline\|attachment` 与 `variant=default\|concise\|full` |
| `GET /api/novelty/runs/{task_id}/report/concise` | 获取结构化简版报告 JSON（`ConciseReport` schema v1） |
| `GET /api/novelty/report-artifacts/{resource_id}` | 查询独立恢复报告资源 |

注意事项：
- 支持 `X-Submission-Id` 配合文件摘要幂等去重；同 ID 内容冲突返回 `409`。
- `progress.stage` 取值：`parse_paper`、`extract_points`、`plan_research`、`research`、`validate_evidence`、`render_report`。
- HTTP 层的 `task_id` 与内部 `ResearchTask.task_id` 相互独立。服务初始化失败时任务接口返回 `503`。

---

## 3. 构建与启动

从仓库根目录操作，使用 `Novelty` Conda 环境：

```bash
conda activate Novelty
python -m pip install -e ".[web,dev]"

# 构建前端静态产物（无 frontend/dist 时后端 API 仍可独立运行）
cd frontend
pnpm install --frozen-lockfile
pnpm build
cd ..

# 启动 FastAPI 服务（默认监听 0.0.0.0:8010）
python -m novelty_agent_framework.main
```

### 常用环境变量

| 变量 | 默认值 | 说明 |
| --- | --- | --- |
| `NOVELTY_HOST` / `NOVELTY_PORT` | `0.0.0.0` / `8010` | 服务监听地址与端口 |
| `NOVELTY_RUNS_ROOT` | `outputs/web-runs` | Web 任务工作区根目录 |
| `NOVELTY_MAX_UPLOAD_MB` | `30` | PDF 上传大小上限（需与前端配置一致） |
| `NOVELTY_FRONTEND_DIST` | `frontend/dist` | 前端静态构建目录 |
| `NOVELTY_EXPERIMENT_PROFILE` | `config/profiles/local-workflow.json` | 选择本地、云端或 Luna Profile |

云端快速切换示例（凭据写入 `backend/.env`，切勿提交）：
- DeepSeek 官方：`NOVELTY_EXPERIMENT_PROFILE=config/profiles/private-cloud-workflow.json` + `DEEPSEEK_API_KEY`
- 硅基流动：`NOVELTY_EXPERIMENT_PROFILE=config/profiles/cloud-workflow.json` + `SILICONFLOW_API_KEY`
- OpenAI GPT-6 Luna：`NOVELTY_EXPERIMENT_PROFILE=config/profiles/openai-gpt6-luna.json` + `OPENAI_API_KEY`

---

## 4. 验证命令

```bash
# 后端 API 与主工作流回归
python -m pytest tests/test_api.py tests/test_workflow.py tests/test_workflow_reviewer.py

# 前端测试与构建
cd frontend && pnpm test && pnpm build
```
