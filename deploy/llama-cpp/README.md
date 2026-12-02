# Novelty llama.cpp 服务

适用于已上传 `DEV-4B`、`DEV-9B`，并解包 `llama-cuda-sm75` 的离线部署。把本目录中的 Shell 脚本放在与这三个子目录同一级。服务通过 `tmux` 会话 `novelty-llm` 运行。

## 服务器端

先用 `nvidia-smi` 确认目标 GPU 可用。若端口还由手动启动的实例占用，回到它原来的启动终端按 Ctrl+C。脚本会在所需端口已占用时退出，并仅能停止自己管理的会话。

```bash
./start.sh DEV-9B
./status.sh
tmux capture-pane -pt novelty-llm | tail -50
./stop.sh
```

默认模型为 `DEV-9B`。切换到 `DEV-4B` 时，先执行 `./stop.sh`，再执行 `./start.sh DEV-4B`。示例使用 GPU 1、端口 8000、单请求并发。DEV-4B 和 DEV-9B 默认都使用 65,536 token，服务的 `/v1/models` 接口也会报告 65,536。可在启动时通过 `CUDA_VISIBLE_DEVICES`、`NOVELTY_LLM_PORT` 和 `NOVELTY_LLM_CONTEXT` 设置 GPU、端口和上下文。变更上下文后要同步客户端 profile。默认关闭思考模式，与基线接口测试一致。日志保存在部署目录的 `logs/llama-server.log`。

## 本机 WSL

通过自己的 SSH 配置保管登录信息。以下示例使用新机别名 `lab-novelty-2080ti`。隧道窗口保持运行。

```bash
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:8000:127.0.0.1:8000 lab-novelty-2080ti
```

在本机的 Novelty 仓库执行以下检查。它使用合成输入验证模型 ID、上下文、文本、图片、JSON 和工具调用回传。

```bash
python3 deploy/llama-cpp/probe.py DEV-9B
no_proxy="${no_proxy:-${NO_PROXY:-}}"
export no_proxy="${no_proxy:+$no_proxy,}127.0.0.1,localhost"
export LOCAL_VLLM_API_KEY=local
export NOVELTY_EXPERIMENT_PROFILE=config/profiles/local-dev-9b.json
```

使用 4B 时，将上述模型 ID 和 profile 换成 `DEV-4B` 与 `config/profiles/local-dev-4b.json`。两个 profile 沿用应用的本地路由键，实际请求各自的 DEV 模型。Reviewer 最多预留 2,048 个输出 token。接入后可继续使用项目原来的 CLI 或 Web 入口。
