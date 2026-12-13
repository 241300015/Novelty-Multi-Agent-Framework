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

### 1.1 任务状态与报告展示的解耦建议

> 设计建议，关联 [Issue #46 的讨论](https://github.com/241300015/Novelty-Multi-Agent-Framework/issues/46#issuecomment-7672766751)。具体拆分方式待架构调查后确定。本建议保留现有视觉方案和验收范围，无需并行维护两套界面。

**同一个任务换一种展示方式，核验结论应当保持一致。** 例如，一个任务可以执行成功（`status=succeeded`），同时仍有部分查新点因技术原因未完成核验。完成页、最近任务入口和报告阅读器应当对这个状态给出一致的解释。

#### 当前实现与复用风险

`frontend/src/api/` 已集中处理请求和响应校验，`features/run-progress/useRun.ts` 负责轮询与重连。提交保护和完成状态判断仍在 `app/App.tsx` 中，报告选择、加载与下载则在 `features/report/ReportView.tsx` 中。复用 API 客户端时，页面依赖的数据也可能随查询方式变化。

以有简版报告的任务为例，`GET /api/novelty/runs/{task_id}?view=reader` 会将 `result` 置为 `null`。若页面只读取 `result.report.conclusions`，就可能把“部分核验未完成”显示为“查新完成”，也无法按结论筛选。当前 `hyl` 的完成页已优先读取 `report.has_incomplete_reviews`。后续可将这条判断规则提取出来，供其他页面共用。

#### 建议的职责划分

| 层次 | 职责 | 示例 |
| --- | --- | --- |
| API 客户端与数据契约 | 明确区分默认查询和轻量阅读查询，校验响应并保留字段缺失的含义 | 阅读页可用 `view=reader`，需要逐点筛选的页面通过默认查询取得完整结论 |
| 共享业务逻辑 | 管理提交、轮询、重连、历史记录和报告选择，向页面提供状态与操作 | 提交响应丢失后保留待确认状态，避免切换页面后重复创建任务 |
| 页面与视觉组件 | 展示业务状态，处理排版、动画、焦点和用户交互 | 页面发出切换报告版本的请求，由共享逻辑选择对应的预览与下载资源 |

建议优先统一以下两条规则，后续可用同一任务核对不同页面的行为。

1. **核验完整性。** 优先使用 `report.has_incomplete_reviews`，保留明确的 `false`。旧任务缺少该字段时，再检查结论的 `incomplete_reason`。单纯的 `semantic_evidence` 表示语义证据不足，不计为技术性未完成。两类信息都缺失时应补查或提示状态未知。
2. **报告版本。** 简版可用结构化 JSON 预览、用对应的 Markdown 下载。选择完整版后，预览和下载都应使用完整版资源。若该版本不可用，应明确提示，避免把默认简版标为完整版。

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
