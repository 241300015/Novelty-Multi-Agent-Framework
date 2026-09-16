# 验收记录（2026-09-17）

## 结论

已实现 Phase 0～4 对应代码，完成离线集成、生产构建、Chromium 页面验证，并在用户明确授权后通过真实 PDF → 外部模型／检索 → 本轮 Markdown 的 HTTP 端到端验收。**桌面 Chrome／Edge 安装验收和服务器 HTTPS 验收仍未完成，不能宣称任务书所有验收项通过。**

## 已实现

- frontend 分支；固定 frontend/ 根目录；后端核心工作流不改写。
- 单 PDF 选择／拖拽／移除，25 MiB 前后端限制，重复字段／多文件／伪 PDF／加密／损坏输入拒绝。
- 生产配置的 PDF processor → PaperInput → reference bootstrap → standard full workflow → Renderer。
- 独立 Run 存储、后台线程执行、持久化状态、重启中断标记、URL 恢复。
- 非重叠轮询，后端终态停止 Run 查询；连接／任务／报告错误分离。
- 原始 Markdown 预览与同字节下载；禁用原始 HTML、危险协议链接和远程图片。
- 节点完成后发布阶段成果，保留原始裁定和不足提示。
- FastAPI 同源静态托管；PWA manifest、图标、静态缓存与主动更新按钮。

## 已测试及证据

| 检查 | 结果 |
| --- | --- |
| `pytest tests/test_pdf_web.py tests/test_api.py tests/test_workflow.py tests/test_workflow_reviewer.py` | 31 项通过 |
| `frontend: npm test` | 3 项通过：轮询无重叠、终态／取消停止、Markdown 安全及格式 |
| `frontend: npm run build` | TypeScript + Vite 生产构建通过；dist 已生成且忽略提交 |
| npm 依赖安装审计 | Vitest 更新到 4.1.11 后 0 vulnerabilities |
| FastAPI TestClient | 新 API 与原 API 回归通过；报告预览／下载／源文件字节一致，路径隔离、重启和错误契约通过 |
| 真实 PDF + 离线工作流 | `examples/MF2033k6lC.pdf` 进入现有文本解析器、图与 Renderer；替换 Demo agents，禁用外部参考服务；全部阶段成果可发布 |
| Headless Chromium，localhost | 上传、刷新恢复、连接中断提示、报告读取失败保持 completed、重试、报告下载通过；无 pageerror |
| 桌面 1440×1080／移动 390×844 | 页面可用，移动端无横向溢出 |
| Service Worker | 注册及接管成功，只缓存静态 shell，无 /api 请求缓存；离线重新打开可见后端不可用提示 |

浏览器脚本：`scripts/check_frontend_browser.py`。本次运行编号 `run-816be3a4751b49d088cd9c9cb2a78b7f`，本地临时 Run 目录完成后已清理，不是生产查新记录。脚本用已有真实报告作为展示 fixture：

`outputs/ARXIV_PAPERINPUT_RECHECK_20260916T111244Z/runtime/full/MF2033k6lC/report/MF2033k6lC-report.md`

该已有报告只用于测试执行器的格式与下载验证，**生产接口不会回退或复用该旧报告**。截图本次保存为 `/tmp/novelty-desktop.png`、`/tmp/novelty-mobile.png`，不作为仓库业务产物。

环境：Python 3.11.15、Node 22.16.0、Vite 6.4.3、Vitest 4.1.11。Python multipart 安装于 /tmp 隔离测试环境，复用现有 Novelty Conda 依赖。TestClient 在受限沙箱内的事件循环唤醒受阻，纯本地测试经自动审批后在沙箱外通过。Chromium 使用已有 Conda 动态库。

## 未测试／阻塞

1. 真实 HTTP 闭环原先因论文外发及费用授权不足被自动审批阻止。用户随后明确回复“允许”，重新审批通过后执行；现已完成，详见下方真实验收。
2. 桌面 Chrome／Edge 安装、独立窗口图标启动及更新交互：已实现配置，但本次仅验证 headless Chromium 的 Service Worker，尚未手工安装验收。
3. 服务器 HTTPS：没有可用验收部署目标，未发布服务器、未修改反向代理。

## 已知限制／暂缓

- 单进程、单执行线程；不能多个 workers 共享 Run 目录。服务重启仅标记中断，不续跑。
- 不支持取消任务、历史列表、用户权限、公共上传服务、非根路径部署。
- Markdown 图片、公式及相对资源不作为首版支持承诺；表格、标题、列表、引用、链接和正文已验证。
- MinerU／模型凭据与检索可用性仍取决于现有后端部署配置。
- 本次真实输入的标题被既有解析器识别为封面“研 究 生 毕 业 论 文”，属于后端标题提取质量问题；本轮未修改解析核心或伪造更正报告。
- 工作流发生了已处理的工具／策略异常，最终两个查新点仍证据不足。HTTP 闭环通过不等于所有检索调用成功或所有查新点得到充分证据。


## 用户授权后的真实验收

- Web Run：`run-d7b6a09ab4ec4805849174a0c15eecd7`。
- 内部 Runtime Run：`run-5be613691ff848628287172ecf43ce56`；状态 SUCCESS。
- 开始：2026-09-17 01:29:45 +08:00；完成：01:41:50 +08:00；HTTP 观察总时长 726.707 秒（约 12 分 7 秒）。
- 样本：`examples/MF2033k6lC.pdf`；生产配置、真实 MinerU 解析（90 页、91 条参考文献），没有替换 Demo agents、测试执行器或旧报告。
- 通过 localhost:18011 的真实 TCP HTTP 上传，202 返回耗时 0.031 秒；后台继续执行，浏览器中途刷新仍恢复原 Run。
- 查新点提取、首轮调研、审查、补充调研和 Renderer 均执行。最终 3 个查新点、2 张已接受证据卡；NP-1／NP-3 为 insufficient_evidence，NP-2 为 reviewed，前端未改写这些状态。
- 三项阶段成果均可经 API 和浏览器面板读取；原始报告 27,517 字节，预览 UTF-8 编码、下载、本轮 Renderer 文件及发布副本逐字节一致。
- SHA256：`f746c30fd6f291c489e34c04789cb433e558192d5b204e753c3176406d02cc35`。
- 完成后关闭并重启本地服务，浏览器仍恢复 completed、展示报告和全部成果；下载哈希一致，刷新可恢复，移动端无横向溢出，无 pageerror。测试服务已停止。

本轮原报告（本地 outputs，不加入源码提交）：

`outputs/frontend-live-20260917/run-d7b6a09ab4ec4805849174a0c15eecd7/report.md`

[机器可读验收记录](validation/20260917-live.json)包含状态观测、浏览器结果、输入与报告哈希、已处理异常类型计数和模型用量。记录的工作流计价估算约 ¥4.42，仅代表 Runtime 已记录调用，不是服务商账单，也不包含工作流之前解析等步骤的完整费用。
