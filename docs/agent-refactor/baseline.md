# 基线、环境与回放

2026-12-04 在指定 WSL 工作树运行。使用 Novelty Conda 环境的 Python 3.11.15 和 pytest 9.1.1。项目代码从本树导入。原提交 `625100e9` 默认套件 2436 通过、11 跳过。复测旧默认时设置 `PYTHON_DOTENV_DISABLED=1` 隔离开发者配置。在线探针使用独立进程和用户授权复制的本树 `backend/.env`，该文件权限 0600，Git 忽略。没有把凭据放进配置清单。

## 环境判断

| 项目 | 证据与限制 |
|---|---|
| GPT | `openai-gpt6-luna` 配置通过项目 Chat 客户端返回 OK。加强版探针 6 组通过，12 次请求，实际响应模型均为 gpt-6-luna，输入合计 2071、输出 221 token。仅统计本次探针。原件 `outputs/refactor/probes/gpt-verified.json`，SHA-256 为 `12265a62c5c3267df1196a7ec75c8856e6e1a46213654a802e3b2aea6cf290e0`。验证两次依赖读取、JSON、携带工具时禁用调用、Schema、多调用、状态和真实追问。未验证视觉、原生思考续接、窗口上限或 Responses。现有价格表没有该模型，费用未知。 |
| 本地 | [DEV-4B 和 9B 记录](model-check.md)区分首次通过、后续断线和未部署。两份配置都使用 65536。不能把旧服务名或配置值当作在线证明。 |
| 检索与解析 | [工具实测](retrieval-check.md)覆盖 arXiv、原文读取和 MinerU。Springer 元数据 403 单列，不能推断为没有文献。 |
| 启动 | [预检说明](preflight.md)列出每个入口的角色、预算归属和空缺。预检通过仍需要实际服务验证。 |

示例命令从本树根目录执行。为每次在线探针选用新文件。

```bash
export PYTHONPATH=backend/src:.
python scripts/inspect_config.py --entrypoint full_workflow --output outputs/refactor/full.json
python scripts/probe_agent_protocol.py --profile config/profiles/openai-gpt6-luna.json \
  --extended --output "outputs/refactor/probes/gpt-$(date +%s).json"
PYTHON_DOTENV_DISABLED=1 python -m pytest -o addopts= -q tests/test_agent_legacy_replay.py \
  tests/test_runtime_journal.py tests/test_trajectory.py tests/test_transport_trace.py
```

## 旧链等价检查

第一批提交 `d0fbc94c2` 在本树内导出的独立快照上运行默认全套测试，2535 通过、11 跳过。跳过项没有计入通过。

[双点同名夹具](../../tests/fixtures/agent_legacy/README.md)在起点源码上核对原始行为。新实现交叉运行详细调试和轨迹开关。25 个请求、模型选项、材料和报告引用均以真实派发边界和映射后的固定散列核对。第一次提点读选择未获签发，模型请求已消耗一次，非法读取没有执行。检查 `extractor.verify` 的失败码和父响应，再查后续请求的纠正信息及通过事件。菜单生成的调用也通过客户端请求 ID 绑定到原始选择。两个同名任务的 Reader 各自关联至本点报告。该测试以固定 HTTP 响应隔离模型随机性。

## 如何选择留存与恢复

在 `project.runtime_debug.trajectory` 选择 `off`、`metadata` 或 `approved`。旧配置默认关闭新索引。标准角色至少需要元数据。关闭详细调试时只保留已启用的最小索引。模型 START 和按阶段、子任务的物理预留始终在已安装管理器时执行。Web 费用账本单独处理确认未派发、未知和迟到用量。对同一请求取最后的用量快照，不能把里程碑重复求和。

`approved` 仅供允许在本地保留的去敏合成夹具，且须开启详细调试。新增对象没有加密或自动到期删除。限时公开续接对象另有[过期拒读和显式撤权](recovery.md)。普通诊断和业务副本不随其自动清理。不要用于需要全量到期删除或原生私有消息持久化的材料。原生推理与签名保持在内存，公开视图仅保留状态说明。新索引和对象不复制到旧实验归档。既有详细调试文件及工作区副本仍需按项目授权分别管理，关闭新索引不删除旧文件。

```bash
python scripts/replay_trajectory.py "$run_dir" --run-id "$run" --paper-id "$paper"
python scripts/replay_trajectory.py "$run_dir" --run-id "$run" --paper-id "$paper" \
  --point-id NP-1 --task-id T-1 --event-id "$event" --include-payload
```

离线入口验证提交头、序号、父关系及所选对象。缺权或缺正文不提供原样请求。断尾、篡改、未知写入与在途取消需先核对，不能盲目重发。此处提供只读回放，新进程继续执行还需要原权限、预算、时限和已确认的业务检查点。回退时新建运行并选择原配置。关闭索引不会关闭已修复的预算约束。
