# 模型部署与算力使用手册

本手册面向项目成员，覆盖实验室 RTX 2080 Ti 多卡 `llama.cpp` 本地推理、本机 WSL 隧道接入、AutoDL 云端算力租用与本地视觉读图模型选型。

> 运维脚本速查见 [deploy/llama-cpp/README.md](../deploy/llama-cpp/README.md)；模型配置与回退规则见 [config/README.md](../config/README.md)。

---

## 1. 算力环境分工

| 环境 | 资源 | 职责 |
| --- | --- | --- |
| 实验室开发环境 | 共享 7× RTX 2080 Ti（11 GB，Turing SM 7.5）；常态按需单卡或多卡独立端口运行 | 日常开发、接口联调、Thinking / Tool Calling / 多模态验证、小模型回归 |
| 云端实验环境 | AutoDL 按量计费 GPU（如 PRO 6000 96 GB，Blackwell SM 12.0） | 大模型、长上下文高精度推理、量化与缓存实验、批量查新评测 |
| 商业 API | 硅基流动 / DeepSeek 官方 / OpenAI GPT-6 Luna | 能力对照、跨模型验证、质量与成本基线 |

原则：实验室验证通过后再申请云端算力；RTX 2080 Ti（SM 7.5）与云端新架构 GPU 在 BF16、注意力后端和量化算子上存在差异，切勿直接照搬 Turing 专用二进制或精度参数。

---

## 2. 实验室多卡 `llama.cpp` 部署与接入

### 2.1 模型与默认 Profile

| API 模型 ID | 模型与量化 | 视觉投影 | 默认上下文 | Novelty Profile |
| --- | --- | --- | --- | --- |
| `DEV-4B` | Qwen3.5-4B Q8_0 | FP16 | 65,536 tokens | [local-dev-4b.json](../config/profiles/local-dev-4b.json) |
| `DEV-9B` | Qwen3.5-9B Q4_K_M | FP16 | 65,536 tokens | [local-dev-9b.json](../config/profiles/local-dev-9b.json) |

服务仅监听服务器回环地址 `127.0.0.1`，通过 `tmux` 后台运行。每个实例独占一张 GPU 与一个端口，支持并行启动多个实例。

### 2.2 服务器端启动、查看与停止

向维护者获取 SSH 信息并在本机 `~/.ssh/config` 配置别名（示例为 `lab-novelty-2080ti`）：

```sshconfig
Host lab-novelty-2080ti
    HostName <服务器地址>
    User <用户名>
    Port <SSH端口>
    ServerAliveInterval 60
    ServerAliveCountMax 3
```

登录服务器后进入部署目录（包含 `DEV-4B/`、`DEV-9B/`、`llama-cuda-sm75/` 与 `deploy/llama-cpp/` 脚本）：

```bash
ssh lab-novelty-2080ti
cd "$HOME/lya/novelty-local-model-v2"

# 启动前先查看各卡显存、占用进程和已有实例
./status.sh

# 单实例（默认 DEV-9B、GPU 1、端口 8000）
./start.sh

# 或多卡多端口并行启动（按实际空闲 GPU 选择编号或 UUID）
./start.sh DEV-4B --gpu 1 --port 8000
./start.sh DEV-9B --gpu 3 --port 8001

# 查看指定端口状态 / 停止指定端口实例
./status.sh --port 8001
./stop.sh --port 8001
```

- 端口 `8000` 使用 `tmux` 会话 `novelty-llm` 和日志 `logs/llama-server.log`；其他端口带端口后缀（如 `novelty-llm-8001`、`logs/llama-server-8001.log`）。
- 命令行 `--gpu` / `--port` 优先于环境变量 `CUDA_VISIBLE_DEVICES` / `NOVELTY_LLM_PORT` / `NOVELTY_LLM_CONTEXT`。切换同一端口模型前先执行 `./stop.sh --port <PORT>`。

### 2.3 本机 WSL 隧道连接与探针验收

保持隧道终端运行（如需同时访问 8001，追加 `-L 127.0.0.1:8001:127.0.0.1:8001`）：

```bash
ssh -N -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:8000:127.0.0.1:8000 lab-novelty-2080ti
```

在另一个终端进入 Novelty 仓库执行探针（检查模型 ID、64K 上下文、文本、图像、JSON 与工具调用回传）：

```bash
no_proxy="${no_proxy:-${NO_PROXY:-}}"
export no_proxy="${no_proxy:+$no_proxy,}127.0.0.1,localhost"
export LOCAL_VLLM_API_KEY=local
export NOVELTY_EXPERIMENT_PROFILE=config/profiles/local-dev-9b.json

curl --noproxy 127.0.0.1 -fsS http://127.0.0.1:8000/v1/models
python3 deploy/llama-cpp/probe.py DEV-9B --base-url http://127.0.0.1:8000/v1
```

使用 `DEV-4B` 时将模型 ID 和 profile 替换为 `DEV-4B` 与 `config/profiles/local-dev-4b.json`。

### 2.4 验证 Qwen 思考模式与真实论文冒烟

工作流默认关闭 thinking。如需单独验证 `reasoning_content` 分离（仅对单次请求生效）：

```bash
curl --noproxy 127.0.0.1 -fsS --max-time 120 \
  http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"DEV-4B","messages":[{"role":"user","content":"Compute 17 times 23 plus 14. Give the result as a number."}],"temperature":0,"max_tokens":1024,"reasoning_budget_tokens":128,"chat_template_kwargs":{"enable_thinking":true}}' |
  python3 -c 'import json, sys; msg = json.load(sys.stdin)["choices"][0]["message"]; print("reasoning:", bool(msg.get("reasoning_content")), "answer:", bool(msg.get("content"))); sys.exit(0 if msg.get("reasoning_content") and msg.get("content") else 1)'
```

使用仓库内置样例运行端到端本地验证（清空云端密钥避免触发回退）：

```bash
SILICONFLOW_API_KEY= DEEPSEEK_API_KEY= python scripts/run_full_workflow_live.py \
  --paper-json examples/paper-samples/original-b-music-generation-paper-input.json \
  --profile config/profiles/local-dev-4b.json \
  --isolated-config --max-concurrency 1 \
  --runs-root outputs/llama-live
```

运行完成后检查编号目录下的 `run.json`（确认 `SUCCESS`）及 `rendered_report_paths` 指向的 Markdown 报告。

---

## 3. AutoDL 云端算力租用与验收流程

### 3.1 租用前与准入检查

进入云端实验前须先在实验室环境完成接口与单样例验证，并记录：
- 实验目标、Novelty Git commit、模型权重 revision、预算上限与停止条件；
- AutoDL 控制台实际报价、GPU 型号、主机下架日期及数据合规确认（仅上传公开或经授权脱敏材料）。

### 3.2 实例操作要点

1. 默认按量计费、单卡租用；区分 GPU 型号中的 “PRO 6000” 与平台 “容器实例 Pro”（后者可能另收系统盘费用）。
2. 大量下载或轻量文件准备时先关机并以**无卡模式**启动，节省 GPU 费用；较重编译与推理验证切回有卡模式。
3. 云端基础镜像需按目标 GPU 架构安装匹配的 CUDA / PyTorch / 推理框架（AutoDL 不支持直接导入外部自定义 Docker 镜像，需在云端复现后再保存平台镜像）。
4. 实验结束立即导出日志、用量汇总、配置快照与报告，随后释放或关停实例，避免空转计费。

### 3.3 服务上线最小验收清单

- [ ] `/v1/models` 与 `/v1/chat/completions`（流式与非流式）正常响应
- [ ] Thinking 开关与 `reasoning_content` / `content` 分离符合协议
- [ ] Tool Calling 参数可解析、工具结果可回传、超时/异常可被客户端捕获
- [ ] 至少一个公开样例端到端跑通，日志、用量与报告产物可追溯
- [ ] 停止重启后配置可恢复，无需重装依赖

---

## 4. 本地读论文图表的视觉模型选型参考

MinerU 已为论文插图保留 `images/` 路径、页码、图注与边界框，`backend/env/model_client.py` 也支持 `image_url`。如需在单卡 64K 上下文下兼顾论文图表阅读，可优先评估：

| 候选模型 | 原生上下文 | 选型定位 |
| --- | --- | --- |
| **Qwen3.5-4B** | 262,144（自带视觉编码器） | 权重小，单卡易为视觉推理与 64K KV 缓存留出显存，适合优先试测 |
| **Qwen3.5-9B（4-bit）** | 262,144（自带视觉编码器） | 复杂多子图与图表推理能力更强，需用目标论文实测量化精度 |
| **Qwen3-VL-8B-Instruct（4-bit / GGUF）** | 262,144 | 适合验证图例、坐标读数与曲线对比；BF16 权重+64K KV 超 24 GiB，单卡需 4-bit 量化 |

若需保留接近满窗的纯文本容量，建议将图表单独送入视觉模型，再把包含图号、数值与单位的结构化摘要交回正文分析流程，保留页码与图号供 Reviewer 回查。

> 历史 RTX 3090 / vLLM / Qwen2.5-7B 详细手册已归档至 [docs/archive/Novelty_本地LLM使用手册.md](archive/Novelty_本地LLM使用手册.md)。
