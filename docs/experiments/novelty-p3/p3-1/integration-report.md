# NOVELTY-P3-1A V1.1 集成验收

Track A 合流及验收完成。受测生产代码为 `53619a87a6fde8a20c1549426dd058d60eedc643`，分支为 `feat/p3-integration`。此提交包含两条输入分支和一组 DEV 客户端集成测试。归档提交还包含补充云端 Mock 校验入口、报告和快照。Track B 可从远端 `feat/p3-integration` 顺序合入业务 Prompt。[集成基线](integration-baseline.json) · [状态接口](status-contract.json)

| 验收 | 结果 |
| --- | --- |
| P3-1A-A01 | 两个输入版本已固定，Git 自动合流无文本冲突。11 个主线文件和 53 个 Phase 2 文件逐个与各自来源的 Git blob 对比一致。 |
| P3-1A-A02 | 默认、关闭和仅状态三模式通过对应测试。归档 46 条 Mock HTTP 实际载荷，包含 DEV-4B／9B 和两个云端配置。线上模型派发 0 次。 |
| P3-1A-A03 | 后端 2,454 项通过，前端单测 10 项通过、浏览器测试 19 项通过，构建成功。固定主线关闭模式及历史 S0 回放均通过。 |
| P3-1A-A04 | 合流代码、有效配置、展开请求和状态接口已冻结，具备 Track B 接入起点。 |

## 输入与合流

| Git 身份 | 提交 |
| --- | --- |
| 合流前本地与远端 `main` | `ce42f39b4f53e8618d40aff981ae98c3fe332998` |
| 合流前本地与远端 `feat/status_bar` | `4ef570ab9daec0489eedaabbca4eb02613da88fe` |
| 共同祖先和历史 S0 | `625100e9824de16f8d30e14767e8a62fe84196b4` |
| 自动合流树 | `98997bbe019e4e62969f7dce3b453b1e1c3d05d6` |
| 受测快照 | `53619a87a6fde8a20c1549426dd058d60eedc643` |

Git 工作树为 `D:/dev/codex/p3-integration/Novelty-Multi-Agent-Framework`。主线检出已有两个部署文件修改和未跟踪资料，均留在原工作区。既有 Phase 2 检出干净。Track A 从核实过的主线提交创建，保留两条输入为合流提交的父提交。业务 Prompt 模板相对主线逐字节一致，Track B 仍在自己的分支。桌面端关联接口未识别该 WSL 联结工作树，Git 工作树可从上述路径使用。

主线 Coordinator 仍仅在显式声明 `json_schema` 的 DEV 部署上附带 `ReportNarrativeDraft` 约束，并继续校验业务草稿。两个 profile 及部署脚本保留 65,536 的配置。Phase 2 状态、角色包装器、恢复交接和原有预算门控保留。补上的集成测试同时观察实际 DEV 角色客户端的状态尾部、工具收尾以及 Coordinator 请求的结构化输出。两条线的交叉验证未发现需要更改生产逻辑的冲突。[DEV 回归](../../../../tests/test_p3_integration_contract.py) · [Phase 2 架构](../../novelty-p2/state-architecture.md)

## 状态及客户端契约

`HARNESS_STATUS_V1` 后接 JSON envelope。默认模式为 `status_and_protocol`，Planner 使用 `progress, search`，Researcher 使用 `progress, search, evidence`。语义线索可单独配置。协议 v1 的公共文字和角色说明由 Track A 维护。当前状态附在请求尾部，旧快照进入 Trace。原 User 文字、图像部件及 Assistant/Tool 配对保留。外部材料中的同名标识按普通内容处理，预算快照的权限仍由对应运行时控制。[状态接口](status-contract.json)

合流前分别按两种旧投影设置从 `main` 和历史 S0 生成固定响应对照。规范化只处理旧动态 System 状态里的随机 Invocation ID，以及 SearchExecution 的运行实例 ID 和起止时间。两套对照的 SHA-256 均为 `1c33c171366b0fb11dfc26f6c78a7a5ecfbfe8ca63da012d3ee33468c64781f5`。合流后在 typed 与 legacy 入口分别测默认 S2 和显式 `off` 的 S1，各组合覆盖旧状态开关。S1 的实际请求、Provider 查询、候选、读证和 Validator 结果与对应固定主线逐项相等。S2 的旧动态 System 状态均为 0，每个请求只保留一条可信最新状态，且与同轮 Trace 相等。固定回放保留三次 arXiv 夹具派发与一张 Validator 采纳卡。

| 证据 | 范围 |
| --- | --- |
| 固定真实序列化边界 | 8 个配置格共 32 条 Planner/Researcher 请求。Tool、Assistant、业务输出及请求选项经过对比。 |
| DEV 生产配置 Mock | 双 profile 共 8 条。实际 Planner、局部 Researcher Harness 工具配对和预算收尾，以及 Coordinator schema。 |
| 两套云端生产配置 Mock | 共 6 条。SiliconFlow 与官方 DeepSeek 分别保留其 thinking 表达。Coordinator 的云端 JSON 对象请求保留原契约。 |
| 其余客户端与角色入口 | 全仓回归中的官方 Luna、通用兼容接口、DeepSeek、vLLM 计量、原生及文本菜单、Researcher 工作流入口、状态作用域和交接去重。 |

真实模型派发为 0。使用固定 HTTP 响应验证了项目的模型及 Provider 客户端契约。llama.cpp 服务脚本通过 Shell 语法检查，探针通过 Python 语法检查。实际服务上线、显存压力以及模型服从度留在真实服务验收范围。Phase 2 两次研究的身份和结果沿用原归档。[实际展开 Prompt 与请求](expanded-prompt-snapshot.json) · [云端校验入口](../../../../scripts/novelty_p3_cloud_wire.py)

## 全仓非实时回归

从受测 Git 提交精确导出源码，在 WSL Ubuntu x86_64 独立网络命名空间执行。后端使用 Python 3.12.3、pytest 9.2.0、Pydantic 2.14.4 和 httpx 0.29.0。前端以 Node v24.21.0、pnpm 11.24.0 和锁文件安装，复用已有离线缓存。浏览器测试运行在隔离回环网络，测试专用 API 回执被拦截。

| 套件 | 通过 | 失败 | 跳过或排除 |
| --- | ---: | ---: | --- |
| 后端 pytest | 2,454 | 0 | 5 跳过，另有 8 个带 `live` 标记的用例按命令排除 |
| 前端 Vitest | 10 | 0 | 0 |
| 前端 Playwright | 19 | 0 | 2 个需要注册本地真实后端资源的场景 |
| 前端类型检查与构建 | 成功 | 0 | Vite 报告现有大分包提示 |

后端 5 项跳过由 2 项 Reader 对象栅格化缺 Python Playwright，以及 3 项旧 Reviewer 缺备份原文组成。浏览器测试第一次受继承代理影响，第二次缺 Playwright 1.63.0 默认查找的浏览器构建。最终清除测试进程的代理并使用仓库已支持的 `PLAYWRIGHT_CHROMIUM_EXECUTABLE` 指向本机 Chromium 151.0.7922.34。两项历史报告回放从已有本地工件按原路径补齐，并在隔离副本中通过。两次环境失败的恢复过程未修改业务代码、测试断言或跳过条件。[版本、命令与跳过记录](integration-baseline.json)

### 复查入口

先用 `git archive` 分别导出受测提交、合流前主线和历史 S0，以下 `$MAIN_SRC`、`$S0_SRC` 和 `$PROOF_TMP` 指这些源码目录和可写临时目录。在受测源码根目录使用项目虚拟环境：

```bash
PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net python -B -m pytest -o addopts= -q -rs -m 'not live'

PYTHONPATH="$MAIN_SRC/backend/src:$MAIN_SRC" PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B scripts/novelty_p2_replay.py \
    --source-root "$MAIN_SRC" --output "$PROOF_TMP/main.json"
PYTHONPATH="$S0_SRC/backend/src:$S0_SRC" PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B scripts/novelty_p2_replay.py \
    --source-root "$S0_SRC" --output "$PROOF_TMP/s0.json"
cmp "$PROOF_TMP/main.json" "$PROOF_TMP/s0.json"

PYTHONPATH=backend/src:. PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B scripts/novelty_p2_closure_replay.py \
    --s0 "$PROOF_TMP/main.json" --source-root . --source-commit 53619a87a6fde8a20c1549426dd058d60eedc643 \
    --output "$PROOF_TMP/integration-wire.json"

PYTHONPATH=backend/src:.:tests PYTHON_DOTENV_DISABLED=1 \
  unshare --user --map-root-user --net python -B "$TRACK_A_ARCHIVE/scripts/novelty_p3_cloud_wire.py" \
    --output "$PROOF_TMP/cloud-wire.json"
```

`$TRACK_A_ARCHIVE` 指下述研究归档提交的检出目录。前端在受测源码的 `frontend/` 中运行。为浏览器提供已安装的可执行文件，隔离网络时先启动 `lo`。历史回放工件按该测试文件引用路径只读复制到临时副本。

```bash
pnpm install --offline --frozen-lockfile
pnpm test
env -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u http_proxy -u https_proxy -u all_proxy \
  NO_PROXY=127.0.0.1,localhost PLAYWRIGHT_CHROMIUM_EXECUTABLE="$CHROMIUM_BINARY" \
  unshare --user --map-root-user --net bash -c 'ip link set lo up && pnpm test:e2e'
pnpm build
```

## 双轴审计与 Track B 交接

### Standards

独立审计记录一处沿袭的提示组织偏离。项目框架规范要求 Prompt 在 `prompts/` 版本化，Harness 协议已在 `core/harness_status.py` 集中按 v1 维护。Track A 保留已验证的生成路径，通过实际展开工件登记动态文字。审计还指出 DEV 测试直接使用局部 ToolCallHarness。其覆盖范围按局部工具与客户端记录，配置工厂、角色入口、完整 Reader/Validator 和交接另由固定回放及后端测试覆盖。[仓库规范](../../../../docs/code-framework-detailed.md)

### Spec

独立审计提出两处验证缺口和一处覆盖范围澄清。已补验两套实际云端 profile 的 Mock 请求，并跑完独立前端单元、浏览器和构建套件。局部 DEV 收尾与工作流预算、恢复和交接分别有测试证据。本阶段剩余边界为真实模型服务和上述环境或历史资源依赖。

Track B 使用归档分支作为合入起点。状态栏格式、角色白名单、公共和角色协议、作用域及客户端兼容性由 Track A 维护。Track B 负责业务 Prompt、Skill 及其他模型可见指令，后续联合 Gate 1 另行验收。方法参考涵盖每轮替换、展开 Prompt 快照与合流检查。[书稿第 2 章](https://github.com/bojieli/ai-agent-book/blob/v3.0/book/chapter2.md) · [第 7 章](https://github.com/bojieli/ai-agent-book/blob/v3.0/book/chapter7.md) · [第 10 章](https://github.com/bojieli/ai-agent-book/blob/v3.0/book/chapter10.md)
