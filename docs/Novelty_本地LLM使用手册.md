# Novelty 本地 LLM 使用手册

当前开发基线使用实验室 RTX 2080 Ti 上的 llama.cpp CUDA 服务。Novelty 在自己的电脑上运行，通过 SSH 隧道访问 OpenAI 兼容 API。模型权重放在服务器上。

## 模型与默认配置

| API 模型 ID | 模型和量化        | 视觉投影 | 默认窗口      | Novelty profile                                          |
| ----------- | ----------------- | -------- | ------------- | -------------------------------------------------------- |
| `DEV-4B`  | Qwen3.5-4B Q8_0   | FP16     | 65,536 tokens | [local-dev-4b.json](../config/profiles/local-dev-4b.json) |
| `DEV-9B`  | Qwen3.5-9B Q4_K_M | FP16     | 65,536 tokens | [local-dev-9b.json](../config/profiles/local-dev-9b.json) |

两个模型各使用一张 RTX 2080 Ti。部署脚本默认选 GPU 1、端口 `8000` 和单请求并发。服务只监听服务器的 `127.0.0.1`。直接执行 `./start.sh` 会选择 DEV-9B，也可以显式指定模型。

## 服务器上启动与切换

向组内维护者获取 SSH 地址、端口、账号和部署目录。以下示例使用 SSH 别名 `lab-novelty-2080ti` 和服务器目录 `~/lya/novelty-local-model-v2`。在本机的 `~/.ssh/config` 填写实际连接信息。

```sshconfig
Host lab-novelty-2080ti
    HostName <服务器地址>
    User <用户名>
    Port <SSH端口>
    ServerAliveInterval 60
    ServerAliveCountMax 3
```

服务器部署目录需要包含 `DEV-4B/`、`DEV-9B/`、`llama-cuda-sm75/` 和 [服务脚本](../deploy/llama-cpp/README.md)。服务通过 `tmux` 会话 `novelty-llm` 在后台运行。

```bash
ssh lab-novelty-2080ti
cd "$HOME/lya/novelty-local-model-v2"
nvidia-smi
./status.sh
./start.sh DEV-4B
```

确认所选 GPU 可用再启动。切换模型前先确认没有进行中的共享任务，然后执行 `./stop.sh && ./start.sh DEV-9B`。服务日志位于 `logs/llama-server.log`。关闭 SSH 隧道只会断开本机访问，后台服务仍继续运行。

`CUDA_VISIBLE_DEVICES`、`NOVELTY_LLM_PORT` 和 `NOVELTY_LLM_CONTEXT` 可在启动时覆盖默认值。调整上下文后，要同步对应 profile，并通过 `/v1/models` 的 `meta.n_ctx` 核对服务端窗口。

## 在本机 WSL 连接与验收

保持隧道所在的终端运行。

```bash
ssh -N -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:8000:127.0.0.1:8000 lab-novelty-2080ti
```

在另一个 WSL 终端进入 Novelty 仓库，使用与当前服务模型一致的 profile。

```bash
export LOCAL_VLLM_API_KEY=local
export NOVELTY_EXPERIMENT_PROFILE=config/profiles/local-dev-4b.json
no_proxy="${no_proxy:-${NO_PROXY:-}}"
export no_proxy="${no_proxy:+$no_proxy,}127.0.0.1,localhost"
curl --noproxy 127.0.0.1 -fsS http://127.0.0.1:8000/v1/models
python3 deploy/llama-cpp/probe.py DEV-4B
```

探针检查模型 ID、64K 窗口、文本、图像、JSON 和工具调用。切换到 DEV-9B 时，把命令中的模型 ID 换成 `DEV-9B`，profile 换成 `config/profiles/local-dev-9b.json`。五个查新角色通过共享的本地路由指向所选模型。需要单独验证本地模型时，可以将云端凭据变量设为空，避免模型回退。

## 验证 Qwen 思考模式

工作流默认关闭 thinking。DEV-4B 的请求可以设置 `chat_template_kwargs.enable_thinking=true`。服务会在 `message.reasoning_content` 返回推理字段，在 `message.content` 返回最终答案。以下检查只显示两个字段是否存在，并为测试请求预留最终答案的输出空间。

```bash
curl --noproxy 127.0.0.1 -fsS --max-time 120 \
  http://127.0.0.1:8000/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"DEV-4B","messages":[{"role":"user","content":"Compute 17 times 23 plus 14. Give the result as a number."}],"temperature":0,"max_tokens":1024,"reasoning_budget_tokens":128,"chat_template_kwargs":{"enable_thinking":true}}' |
  python3 -c 'import json, sys; msg = json.load(sys.stdin)["choices"][0]["message"]; print("reasoning:", bool(msg.get("reasoning_content")), "answer:", bool(msg.get("content"))); sys.exit(0 if msg.get("reasoning_content") and msg.get("content") else 1)'
```

预期显示 `reasoning: True answer: True`。Novelty 客户端也能捕获推理字段。这个请求只对本次调用开启 thinking。

## 用真实论文运行完整工作流

在已安装 Novelty 依赖的本机环境中，通过同一个 SSH 隧道运行。示例使用仓库已有的 PaperInput，从查新点提取运行到报告渲染。已有 PaperInput 的入口可以直接用于模型验收。

```bash
SILICONFLOW_API_KEY= DEEPSEEK_API_KEY= python scripts/run_full_workflow_live.py \
  --paper-json docs/experiments/20260928_arxiv_local_live/runs/0001/paper-input.json \
  --profile config/profiles/local-dev-4b.json \
  --isolated-config --max-concurrency 1 \
  --runs-root outputs/llama-live
```

检查编号目录下的 `run.json` 和 `result.json`。运行状态为 `SUCCESS` 时，可以从 `rendered_report_paths` 找到 Markdown 报告。运行目录还保留了节点状态和模型请求记录，便于核对 Reviewer、Coordinator 与实际调用的模型。

## 2026-12-03 验收记录

- DEV-4B 在 RTX 2080 Ti 上通过 64K 接口探针。DEV-4B 在服务器上、DEV-9B 在 WSL 本地 CPU 上均通过 thinking 开关验证。开启时，Novelty 捕获到 `reasoning_content`，最终答案仍可单独读取。
- 样例 `MF2033k6lC` 在 DEV-4B 上完整运行两轮。运行目录为 `outputs/llama-dev4b-64k-20261203/0002`，`run.json` 为 `SUCCESS`。89 次模型调用均由 DEV-4B 完成，最大单次输入为 23,273 tokens。工作流生成完整和简洁两份 Markdown 报告。该轮保留了检索配额事件，三个查新点最终均标记为证据不足。
- 首轮运行在 Coordinator 汇总时遇到结构错误。修复后，使用首轮的真实 Reviewer 结果单独回放报告节点并通过完整性校验。回放复用 27 次成功的 Reviewer 模型调用和 2 张进入报告阶段的证据卡，产出 3 条查新点结论及两版报告。回放目录为 `outputs/llama-dev4b-64k-20261203/0001-report-replay`。
- Coordinator 使用报告草稿的 JSON Schema 约束输出。两个 llama.cpp profile 都显式允许发送该参数，报告仍执行原有的证据与完整性校验。DEV-9B 的约束汇总另在 WSL 本地 CPU 上用单查新点样例通过验证。

## 旧服务器参考

<details>
<summary>RTX 3090 / vLLM / Qwen2.5-7B 历史使用手册</summary>

> 当前状态：开发 / 调试 / 实验用 Baseline
> 当前模型：Qwen2.5-7B-Instruct
> 推理服务：vLLM / OpenAI-compatible API
> 更新日期：2026-09-25

这份文档解决一个问题：

> **在自己的电脑上运行 Novelty，但让 LLM 推理使用实验室服务器的 GPU。**

你**不需要在自己电脑上下载模型**。

---

### 一、第一次使用

只需要配置一次。

#### 1. 获取服务器登录信息

向组内成员获取：

- 服务器地址
- SSH 用户名
- SSH 端口（如果不是 22）
- 登录方式

这些信息不要提交到 GitHub。

#### 2. 配置 SSH Alias

以下命令都在你自己的 WSL 中执行。

```bash
mkdir -p ~/.ssh
chmod 700 ~/.ssh
nano ~/.ssh/config
```

加入：

```text
Host lab-novelty
    HostName <服务器地址>
    User <用户名>
    ServerAliveInterval 60
    ServerAliveCountMax 3
```

如果有指定端口，再加：

```text
    Port <端口>
```

如果使用 SSH Key：

```text
    IdentityFile ~/.ssh/<PRIVATE_KEY>
```

保存后设置权限：

```bash
chmod 600 ~/.ssh/config
```

测试：

```bash
ssh lab-novelty
```

能进入服务器就说明配置完成。

退出：

```bash
exit
```

以后统一使用
`lab-novelty`，不需要在日常命令、脚本和项目配置中重复填写服务器真实地址。

---

### 二、每次使用模型

#### 第 1 步：确认服务器模型已经启动

登录服务器：

```bash
ssh lab-novelty
```

执行：

```bash
cd ~/llm-service
./status.sh
```

##### 如果模型已经运行

看到类似：

```text
RUNNING: novelty-llm
API OK
```

直接：

```bash
exit
```

进入第 2 步。

##### 如果模型没有运行

先执行：

```bash
nvidia-smi
```

**确认目标 GPU 当前没有其他人的任务。**

然后：

```bash
cd ~/llm-service
./start.sh
```

等待约 30～60 秒。

检查：

```bash
./status.sh
```

直到出现：

```text
API OK
```

然后：

```bash
exit
```

#### 第 2 步：在自己电脑上建立连接

在本地 WSL：

```bash
ssh -N \
  -L 8000:127.0.0.1:8000 \
  -o ExitOnForwardFailure=yes \
  lab-novelty
```

运行以后终端会停在那里。

**这是正常的，不要关闭这个窗口。**

这个窗口就是连接服务器模型的 SSH Tunnel。

#### 第 3 步：测试连接

重新打开一个 WSL 窗口。

执行：

```bash
curl http://127.0.0.1:8000/v1/models
```

如果输出中出现：

```text
qwen2.5-7b-instruct
```

说明连接成功。

现在：

```text
你电脑的 localhost:8000
```

就是实验室服务器上的 LLM API。

#### 第 4 步：让 Novelty 使用服务器模型

进入你本地的 Novelty 项目：

```bash
cd <你的 Novelty-Multi-Agent-Framework 路径>
```

切换到包含本地模型配置的版本：

```bash
git switch experiment/local-llm-baseline
```

设置：

```bash
export LOCAL_VLLM_API_KEY=local
```

当前分支的默认配置会让 PointExtractor、Coordinator、SearchPlanner、
Researcher 和 Reviewer 使用实验室服务器上的 Qwen2.5-7B。

如果需要临时覆盖某个 Agent 的模型，可使用对应的
`NOVELTY_<ROLE>_MODEL` 环境变量，例如：

```bash
export NOVELTY_SEARCH_PLANNER_MODEL=local-qwen2.5-7b
```

不需要修改 Python 代码。

---

### 三、快速检查

如果你只想确认"现在到底能不能用"，依次执行：

#### 服务器

```bash
ssh lab-novelty
cd ~/llm-service
./status.sh
```

应该看到：

```text
RUNNING: novelty-llm
API OK
```

#### 本地

SSH Tunnel 保持运行：

```bash
ssh -N \
  -L 8000:127.0.0.1:8000 \
  -o ExitOnForwardFailure=yes \
  lab-novelty
```

另开终端：

```bash
curl http://127.0.0.1:8000/v1/models
```

能看到：

```text
qwen2.5-7b-instruct
```

就能用。

---

### 四、不用了怎么办

#### 只是不想继续在自己电脑上使用

到运行 SSH Tunnel 的窗口按：

```text
Ctrl+C
```

这只会断开你电脑和服务器之间的连接，**不会停止服务器上的模型**。

即：

```text
SSH Tunnel 生命周期 ≠ LLM Service 生命周期
```

#### 确认整个组现在都不用模型，需要释放 GPU

登录服务器：

```bash
ssh lab-novelty
```

执行：

```bash
cd ~/llm-service
./stop.sh
```

然后：

```bash
nvidia-smi
```

确认显存已经释放。

---

### 五、最常用的命令

服务器模型状态：

```bash
cd ~/llm-service
./status.sh
```

启动：

```bash
./start.sh
```

停止：

```bash
./stop.sh
```

查看 GPU：

```bash
nvidia-smi
```

查看模型日志：

```bash
tmux capture-pane -pt novelty-llm | tail -50
```

本地建立连接：

```bash
ssh -N \
  -L 8000:127.0.0.1:8000 \
  -o ExitOnForwardFailure=yes \
  lab-novelty
```

本地检查 API：

```bash
curl http://127.0.0.1:8000/v1/models
```

Novelty 使用本地模型：

```bash
export LOCAL_VLLM_API_KEY=local
```

---

### 六、出问题先看这里

#### 1. `curl localhost:8000` 连接失败

先看运行 SSH Tunnel 的窗口还在不在。

如果不在，重新：

```bash
ssh -N \
  -L 8000:127.0.0.1:8000 \
  -o ExitOnForwardFailure=yes \
  lab-novelty
```

如果仍然失败，登录服务器：

```bash
ssh lab-novelty
cd ~/llm-service
./status.sh
```

#### 2. `API NOT READY`

查看模型日志：

```bash
tmux capture-pane -pt novelty-llm | tail -50
```

再检查 GPU：

```bash
nvidia-smi
```

#### 3. `novelty-llm` 不存在

模型没有启动。

先：

```bash
nvidia-smi
```

确认 GPU 可以使用。

然后：

```bash
cd ~/llm-service
./start.sh
```

#### 4. 本地 8000 端口被占用

可以临时使用：

```bash
ssh -N \
  -L 18000:127.0.0.1:8000 \
  -o ExitOnForwardFailure=yes \
  lab-novelty
```

此时本地地址变成：

```text
http://127.0.0.1:18000/v1
```

当前项目默认 profile 使用 8000，因此最好优先释放本地 8000
端口，而不是长期改端口。

---

### 七、共享服务器使用规则

这是共享 GPU 服务器。

启动模型前必须：

```bash
nvidia-smi
```

不要：

- 杀掉不认识的进程；
- 抢占其他人的 GPU；
- 修改 NVIDIA Driver；
- 修改系统 CUDA；
- 修改其他人的 Conda 环境；
- 把服务器信息提交到 GitHub；
- 把服务器端口直接开放到公网；
- 长期占用 GPU 却不运行实验。

不确定资源是否可以使用时，先问组内成员。

---

### 八、维护者：当前部署

普通使用者不需要阅读这一节。

当前服务器部署：

| 项目           | 当前配置            |
| -------------- | ------------------- |
| Model          | Qwen2.5-7B-Instruct |
| Precision      | BF16                |
| GPU            | 单张 RTX 3090 24GB  |
| vLLM           | 0.8.5.post1         |
| PyTorch        | 2.6.0+cu124         |
| Transformers   | 4.51.3              |
| Context Length | 32768               |
| API            | OpenAI-compatible   |
| Port           | 8000                |
| Bind           | 127.0.0.1           |

模型磁盘大小约 15 GB。

运行时 GPU 显存占用约 21 GB。

约 21 GB 的显存占用不代表模型权重本身需要 21 GB。显存还包括 KV
Cache、CUDA/vLLM Runtime 和 Workspace。

服务器没有直接向外暴露 8000 端口。开发者通过 SSH Tunnel 访问。

---

### 九、环境隔离

服务器使用两个独立 Conda 环境。

#### `novelty-llm`

负责模型 Serving：

- PyTorch
- CUDA Runtime
- Transformers
- vLLM

不要随意安装 Novelty Framework 的应用依赖。

#### `novelty-app`

负责服务器侧：

- Novelty Framework
- LangGraph
- Pydantic
- 测试
- 集成验证

两边通过 HTTP 通信：

```text
novelty-app
    ↓
localhost:8000
    ↓
novelty-llm / vLLM
```

这样应用依赖升级不会轻易破坏已经验证稳定的模型 Serving 环境。

---

### 十、已知部署问题

#### Hugging Face 无法稳定访问

当前服务器已验证：

```text
Hugging Face direct connection → 不稳定 / 可能超时
ModelScope → 可用
```

模型权重优先通过 ModelScope 获取。

#### pip 下载速度慢

优先使用 NJU PyPI Mirror：

```bash
python -m pip install <PACKAGE> \
  -i https://mirrors.nju.edu.cn/pypi/web/simple
```

#### vLLM 出现 Qwen2Tokenizer 属性错误

曾遇到：

```text
AttributeError:
Qwen2Tokenizer has no attribute all_special_tokens_extended
```

原因是当前 vLLM 0.8.5 与 Transformers 5.x 存在运行时 API 不兼容。

当前验证版本：

```text
Transformers 4.51.3
```

不要在 `novelty-llm` 环境中随意升级 Transformers。

---

### 十一、为什么 Novelty 不需要特殊修改

Novelty 当前调用结构：

```text
Agent
 ↓
ModelRegistry
 ↓
OpenAICompatibleChatClient
 ↓
Model API
```

本地模型只是一个普通模型配置：

```text
local-qwen2.5-7b
```

因此商业 API 和实验室 vLLM 对 Agent 来说没有本质区别。

不要在 SearchPlanner、Researcher、Reviewer、Coordinator 等 Agent
内加入针对本地模型的特殊判断。

---

### 十二、当前验证范围

已经实际验证：

```text
服务器加载 Qwen2.5-7B                 ✓
vLLM API                              ✓
OpenAI-compatible Chat Completion     ✓
JSON 输出                             ✓
服务器 SearchPlanner                  ✓
SSH Tunnel                            ✓
本地 PC 调用服务器模型                ✓
本地 SearchPlanner                    ✓
Researcher Tool Calling               ✓
Reviewer                              ✓
Coordinator                           ✓
完整 Novelty Workflow                ✓
```

目前还没有完成的验证：

```text
多模型 Benchmark
多人并发
正式生产部署
```

所以当前服务用于：

> **项目开发、调试和实验。**

不是正式生产服务。

</details>
