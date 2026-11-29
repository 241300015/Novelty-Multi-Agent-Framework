# 迭代式检索研究分支初始化

日期：2026-11-29。分支为 `experiment/iterative-retrieval`，本地独立工作树位于 `/home/lya3106643285/projects/Novelty/Novelty-Multi-Agent-Framework-iterative-retrieval`。项目通用约定见[分支管理规范](../../git-branch-management.md)。

## 后续实验交付

[H1–H5 综合报告和离线复核入口](REPORT.md) · [实验 I：反馈式检索](feedback/REPORT.md) · [实验 II：递归引文检索](citation/CT-REPORT.md)。以下内容记录分支初始化时的状态。

## 本地开发进度与正式基线

| 对象 | 初始化时的状态 |
| --- | --- |
| 本地 Planner 整合 | `integration/planner-main@81b5fa423b6ef9a131b6f8dd7d87609b5db9b856`。两轮实验均建立在这套功能代码上。 |
| 已验收功能与新分支起点 | 来源为发行分支 `main`，在本仓库由 `origin/main` 定位，完整基线 SHA 为 `6bb4775b96ba40185d57a7ec8fc185a3f33af9b8`。PR #40 将上述本地整合提交作为第二父提交合入，第一父提交已含 PR #41 的 Reader 绑定修复。工作树直接从这个固定 SHA 创建。 |
| 本地名为 `main` 的分支 | `83ee502d92b229cbf2c48810b39abced17036f2e`。与发行提交共同祖先为 `ede08de7bb3cb9b2c5ef7c1a696766683e689f1d`；本地一侧独有一笔论文样本整理提交，发行一侧独有七笔提交。 |

开发进度依据本地提交和工作树核对。本地整合工作树相对自己的 HEAD 有五个 Reviewer、持久化、schema 或测试文件有改动；与上述发行提交比对，剩余差异仅在 `schemas/research_tools.py` 和 `tests/test_full_text_record_reader.py`。Planner、提示词、构建入口和检索 Provider 实现均一致。因此采用已验收且与本地 Planner/Provider 一致的提交作为起点，原工作树中的修改保留在原处。两轮实验的本地分支、已提交数据和复现入口见下表。

## Planner 与 Provider 版本

- **Planner** 使用 `independent_routes`，提示词为 `search_planner.routes` 第 3 版。实现提交为 `a7e758e34605d74d590c2915aa8aef2d106d1370`；本基线的独立 Agent 文件 Git blob 为 `59039a4d3dbef32ab6c7fade2d0fb6a2d3f0073a`，路线 schema blob 为 `5814d80000b7034a9bed278c9bb0c8687b74a9be`。
- **默认行为** 是 A 组原生策略。每项检索任务在一个阶段调用模型一次，同一响应包含 `direct_precedent`（直接前作）、`similar_mechanism`（相似机制）、`similar_effect`（相似效果）三条独立路线。每条路线原生生成 **1–2 个**概念组，组间 AND，组内 1–3 个替代表述用 OR。单次输出校验失败终止该次规划。旧提示词可触发兼容模式，配置也能显式选模式；这里核对的是标准默认入口。
- **Provider** 按基线中 `backend/src/novelty_agent_framework/tools/database_search/providers/` 目录的 Git tree `3dbb436599ace9727b59ab7b49a7adab3aaedd9d` 锁定。实验使用的 arXiv 查询适配器已含独立路线的精确短语编译；arXiv Web 实现最近修改提交为 `ffd58b132404d2b9194b84351471261a27850a4b`。此前两轮实验均使用此检索实现。
- **验证** 在新工作树用既有 WSL 虚拟环境运行了 `tests/test_independent_search_routes.py`、`tests/test_arxiv_web_provider.py`、`tests/test_arxiv_web_limits.py`，共 84 项通过。核对的是本地正式代码及既有离线测试。

证据入口：[Planner 构建](../../../backend/src/novelty_agent_framework/config/factory.py)、[单调用实现](../../../backend/src/novelty_agent_framework/agents/independent_search_planner.py)、[路线约束](../../../backend/src/novelty_agent_framework/schemas/search_routes.py)、[默认提示词](../../../backend/src/novelty_agent_framework/prompts/search_planner/routes.md)、[Provider](../../../backend/src/novelty_agent_framework/tools/database_search/providers/)。

## 两轮实验的分段交付

| 阶段与本地分支 | 提交顺序 | 远端归档 |
| --- | --- | --- |
| 1 · `experiment/planner-group-ablation` | `b8840eed8` 提交运行器及规划；`b1adb3197` 提交检索、候选评价及报告。含 96 份规划、586 组查询响应。 | [报告](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/b1adb3197e8b86e81ab773a20d2124b503e982ae/docs/experiments/planner-group-ablation/REPORT.md) · [原始数据、配置和复现入口](https://github.com/241300015/Novelty-Multi-Agent-Framework/tree/b1adb3197e8b86e81ab773a20d2124b503e982ae/docs/experiments/planner-group-ablation) |
| 2 · `experiment/planner-query-execution-strategies` | 从第一轮终点继续。`e84b3e2c5` 冻结执行预算与语义参照；`7892cacb7` 提交七策略实现和结果。含 60 份新增模型响应、210 条固定草稿轨迹、336 条系统轨迹。 | [报告](https://github.com/241300015/Novelty-Multi-Agent-Framework/blob/7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6/docs/experiments/planner-query-execution-strategies/REPORT.md) · [原始数据、配置和复现入口](https://github.com/241300015/Novelty-Multi-Agent-Framework/tree/7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6/docs/experiments/planner-query-execution-strategies) |

两轮各用原分支、按顺序单独推送。远端链接固定到提交，供能访问项目的 Chat 或协作者直接定位。两轮从本地整合基线增加的文件均在各自实验目录；新分支与它们共享 Planner 功能祖先，实验提交留在各自历史中。

## 预留研究方向

- **Feedback Retrieval（反馈式检索）**：利用实际检索结果，研究查询调整、条件放宽、定向深化及检索预算调度。
- **Recursive Citation Retrieval（递归引文检索）**：利用相关文献的参考文献和正文引用语境，探索技术前作及其引用关系网络。

两个方向暂时共用本分支，是否拆分留待后续开发讨论。

## 本次 Git 操作与范围

在 WSL 检查本地分支、工作树和远端分支指针，随后以固定基线创建独立工作树。历史实验的四笔既有提交按轮发布。分支规范与本初始化记录在新分支分别提交，便于今后独立采纳规范。相对功能基线，本分支仅新增上述两份文档；本次未移动本地或远端 `main`，未迁移历史分支，也未开展机制开发。
