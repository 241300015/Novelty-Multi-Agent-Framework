# 论文查新框架扩展层

该目录参考睿文智评对后端资源进行分类。Multi-Agent 核心位于 `backend/src/novelty_agent_framework/`，并在包内继续拆分 Agent、模型、工作流、接口和适配器。

```powershell
conda activate langgraph
cd D:\novelty-multi-agent-framework
pip install -e ".[web]"
python -m novelty_agent_framework.main
```

- API 文档：`http://localhost:8010/docs`
- 健康检查：`GET /api/novelty/health`
- 提交任务：`POST /api/novelty/runs`
- 查询任务：`GET /api/novelty/runs/{task_id}`

该接口只用于框架联调。可通过 `.env.example` 修改监听地址、端口和 CORS；任务状态暂时保存在进程内。

网页工具是可选能力，默认关闭：

```bash
pip install -e ".[web,webtools]"
python -m playwright install chromium
```

Tavily 只读取独立的 `TAVILY_API_KEY`。Browser 使用隔离的无状态 Chromium context，
只浏览当前论文 Manifest 已登记的公开 URL；部署时仍需通过网络策略阻断私网和云元数据出口。

结构化来源可通过 `retrieval.enabled_sources` 同时注册 `arxiv`、`openalex`，并用
`source_routes` 按语言限制暴露范围。OpenAlex Key 仅从 `OPENALEX_API_KEY` 注入；Crossref
只校验 DOI/题录，不提供全文。中文公开站点 route 必须来自配置，登录、注册、付费和下载
均不在 Researcher 沙箱能力内。Browser 对每次任务使用无 Cookie 临时 context，并以
`NoveltyResearchBot/0.1` 诚实标识自动化访问。
