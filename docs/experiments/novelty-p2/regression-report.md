# Phase 2 回归验收

## S0/S1 固定响应等价

`scripts/novelty_p2_replay.py` 用相同 Planner 草案、模拟的实际 Chat Completions 请求响应和已入库 arXiv HTML，在断网下执行真实 Planner、QueryAdapter、ArxivWebSession、Reader、卡片 Builder 和 Validator。分别在 S0（`625100e98`）和 S1 代码下回放旧动态 System 投影开、关两条路径。固定回放使用同一任务 ID、同一摘录、相同工具授权与限额。

| 验证项 | 旧投影关闭 | 旧投影启用 |
| --- | --- | --- |
| Planner 和 Researcher 已序列化的业务消息、模型配置及工具 Schema | 一致 | 一致 |
| arXiv Advanced 的 URL、编码参数和实际派发顺序 | 3 次，一致 | 3 次，一致 |
| SearchPlan、查询逻辑结果、候选和排序、Reader 引用 | 一致 | 一致 |
| 证据卡内容及 Validator 采纳 | 1 张，同一身份 | 1 张，同一身份 |

S0、S1 的规范化 replay JSON SHA-256 均为 `1c33c171366b0fb11dfc26f6c78a7a5ecfbfe8ca63da012d3ee33468c64781f5`。比较前共同排除的是旧状态消息中随机分配的 Invocation ID，以及 SearchExecution 的运行实例 ID、起止时间。执行参数、请求顺序、候选 ID 和实际原文保留比较。首次构造回放时，候选可能没有旧式 artifact_id；使用正常的 Record Reader 候选摘要地址后完成回放。

启用 S2 后，两模式只在四次模型请求的消息中增加／替换状态栏及协议，Provider、计划、候选、读取和 Validator 的比较项相同。每条路径记录四份投影，分别是一次 Planner 请求和三次 Researcher 请求。S2 的回执保留运行时生成的 ID 和时间，因此整体文件哈希会随运行变化。

## 单条状态栏与客户端

实际走 `OpenAICompatibleChatClient` 及其 `urllib` 边界，覆盖通用兼容接口、本地 Qwen、DeepSeek 与官方 GPT-6 Luna 的 URL／模型分支。接收端使用固定 Mock HTTP。测试覆盖首轮、连续助手／工具消息配对、Tool 禁用的预算收尾、Text Choices、相邻 User 合并、图像部件保留、同名标签按原样保留，以及 Debug 中的历史快照。上下文计量 Mock 接收与实际派发完全相同的序列化载荷。vLLM、DeepSeek 和 Luna 的外部真实服务本次没有发请求。实际联网边界只用于已授权的本地 DEV-4B 文本前缀实验。

## 作用域、计数和事件

测试覆盖不同运行、点、任务、attempt 及并发调用的隔离，重复事件和交接去重，计划恢复跳过 Planner 时的真实发件方，作废或跨范围的引用，分支切换时同点早期查询的可追溯读取。确认失败、未执行、确认空结果和部分成功保留独立状态。Reader 摘要 EOF 不升级整篇阅读状态，构建卡片不升级 Validator 状态，未验证语义需要独立来源才能更新核验状态。预算快照只读，真实预算扣减仍在原 Harness 及模型账本。

S0 基线 13 模块 **263 项通过**。Phase 2 定向回归 23 模块 **388 项通过**，均在隔离网络命名空间运行。以 WSL 临时验证副本减少 Windows 挂载 I/O 带来的测试等待。初始测试对固定输入写入了不存在的候选访问枚举，改为实际支持的 `metadata_only` 后复跑通过。早期 D 盘上的混合回归被终止，避免与 Git 提交争用活动索引锁，完整定向结果来自隔离副本。

## 研究归档版本与请求一致性

最终候选 `efe68df3a` 完成全仓非实时测试，2,447 项通过、5 项跳过，8 项实时用例从该集合排除。程序运行在隔离网络命名空间，耗时 346.60 秒。

实测使用 `938ff9637` 的冻结代码。对这版及最终候选分别离线重建 16 个前缀 × 7 个条件的模型发送体和状态，112 种形态完全一致。规范化整体 SHA-256 为 `3a2985099eea9c6be9c4c21c47dc746fe7d227c640bacd8e2905c11a111e13f6`。最终候选增加的同点早期查询字段只在存在明确历史时呈现。固定研究前缀的发送契约保持一致。

## 收尾验收版本 `5da1841ed`

2026-12-07 在 WSL Ubuntu x86_64 中，用 Git 精确导出 `5da1841ed7f8e45fcc034ff4be933325de93f73b`，以 Python 3.12.3、pytest 9.2.0、Pydantic 2.14.4、httpx 0.29.0 执行。禁用环境文件，使用独立网络命名空间。在候选源码根目录运行以下命令，`python` 指项目虚拟环境的解释器。

```bash
PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net python -B -m pytest -o addopts= -q -m 'not live'
```

**2,449 通过、0 失败、5 跳过、8 排除，264.18 秒。** 五项跳过分别是两项 Reader 对象栅格化测试缺 Playwright，以及三项 Reviewer 历史源材料测试缺原始归档。八项排除均有 `live` 标记，涉及真实 arXiv、FastAPI 工作流、点提取、OCR 或模型服务边界。历史 2,447 项结果仍归属于 `efe68df3a`。提交 `5da1841ed` 对固定模型测试适配了真实 Tool 回执位置、带状态的 User JSON 前缀及 Planner 重试时的状态计数。业务 Prompt、工具参数、约束、证据归属及 Validator 的检查继续执行。

### 实际请求和两种配置路径

S0 使用从 `625100e9824de16f8d30e14767e8a62fe84196b4` 导出的旧实现，分别设置旧投影关闭和启用。S1 在最终代码中显式配置 `mode=off`。S2 从 typed 或 legacy 工厂以未给出新状态配置的输入解析默认值，再把解析结果用于固定响应回放。Typed 和 legacy 各测两组旧投影设置。旧标记统计以真 API 载荷中的动态 System 状态为依据。

| 模式 | 新状态条数 | 旧投影关闭 | 旧投影启用 |
| --- | --- | --- | --- |
| S0 / S1 | 每请求 0 | 无旧动态状态，保留原 Reader/Budget 提示 | 每条轨迹 3 次 Researcher 请求各携带旧 System 状态 |
| 默认 S2 | 每请求 1 | 旧动态 System 状态为 0 | 旧动态 System 状态为 0 |

记录候选 8 格 × 4 个模型请求，每格含 1 次 Planner、3 次 Researcher。固定请求由 `urllib` Mock 接收，arXiv 使用 `httpx.MockTransport`。S0/S1 两组合的完整规范化实际请求和业务结果相等，SHA-256 为 `1c33c171366b0fb11dfc26f6c78a7a5ecfbfe8ca63da012d3ee33468c64781f5`。所有 S2 格及对应 S1 格共有业务部分的 SHA-256 为 `793acad5e8e3937af9cf20021d4e5d8979a46a08b1a88ed87507acfed4fae206`。每格的三次 arXiv 请求、策略、候选和顺序、阅读与一个 Validator 采纳卡一致。实际发出的 Assistant/Tool 配对、工具禁用和模型参数经逐条比较。

四个 S2 格的 Planner 状态版本为 1，Researcher 为 2、5、8。每一份发送的尾部状态与同轮 Debug 投影相等，只有作用域允许的角色字段，并携带协议 v1。全仓测试另覆盖原生和文本菜单、结构化交接去重、跨作用域拒绝、只读预算以及证据阶段。固定 HTTP 边界覆盖功能与序列化，真实文本判断见专项实验。实际外部 Provider 服务不在此次回归范围。[固定请求归档](closure/wire-verification.json)

### 定向复查命令

以下命令的 `$S0_SRC` 为旧提交源码目录，`$FIXTURE_WORK` 为可写临时目录。第一条命令从 S0 解释器路径导入旧实现，第二条从候选源码根目录解析两类配置并核查发送体。

```bash
PYTHONPATH="$S0_SRC/backend/src:$S0_SRC" PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B scripts/novelty_p2_replay.py \
    --source-root "$S0_SRC" --output "$FIXTURE_WORK/s0.json"

PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B scripts/novelty_p2_closure_replay.py \
    --s0 "$FIXTURE_WORK/s0.json" --source-root . \
    --source-commit 5da1841ed7f8e45fcc034ff4be933325de93f73b \
    --output "$FIXTURE_WORK/wire-verification.json"
```
