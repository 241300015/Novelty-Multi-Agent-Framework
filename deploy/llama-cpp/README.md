# Novelty llama.cpp 服务

适用于已上传 `DEV-4B`、`DEV-9B`，并解包 `llama-cuda-sm75` 的离线部署。把本目录中的 Shell 脚本放在与这三个子目录同一级。服务通过 `tmux` 会话 `novelty-llm` 运行。

## 服务器端

在服务器的部署目录执行以下命令。启动前用 `./status.sh` 查看各卡的显存和进程，以及现有实例的模型、GPU、端口、上下文和 API 状态。

```bash
./status.sh
./start.sh DEV-4B --gpu 3 --port 8000
./start.sh DEV-9B --gpu 4 --port 8001
./status.sh
./status.sh --port 8001
./stop.sh --port 8001
```

每个实例使用一张 GPU 和独立的端口，可以同时提供服务。示例中的 GPU 编号应按实际可用显卡选择，也可以传 `nvidia-smi -L` 显示的 GPU UUID。服务绑定服务器的回环地址。

直接执行 `./start.sh` 默认选择 DEV-9B、GPU 1 和端口 8000。两种模型的默认上下文均为 65,536 tokens。也可用 `CUDA_VISIBLE_DEVICES`、`NOVELTY_LLM_PORT` 和 `NOVELTY_LLM_CONTEXT` 设置参数。命令行的 GPU 和端口选项优先于环境变量。切换同一端口的配置前，先按端口停止原实例。

端口 8000 使用 `novelty-llm` 会话和 `logs/llama-server.log`。其他新实例的会话名和日志名带端口后缀，例如 `novelty-llm-8001` 和 `logs/llama-server-8001.log`。

## 本机 WSL

通过自己的 SSH 配置保管登录信息。以下示例使用新机别名 `lab-novelty-2080ti`。隧道窗口保持运行。以下同时转发两个实例。

```bash
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:8000:127.0.0.1:8000 -L 127.0.0.1:8001:127.0.0.1:8001 lab-novelty-2080ti
```

在本机的 Novelty 仓库执行以下检查。它使用合成输入验证模型 ID、上下文、文本、图片、JSON 和工具调用回传。

```bash
python3 deploy/llama-cpp/probe.py DEV-9B --base-url http://127.0.0.1:8001/v1
no_proxy="${no_proxy:-${NO_PROXY:-}}"
export no_proxy="${no_proxy:+$no_proxy,}127.0.0.1,localhost"
export LOCAL_VLLM_API_KEY=local
export NOVELTY_EXPERIMENT_PROFILE=config/profiles/local-dev-9b.json
```

双实例配置下，4B 使用 8000，9B 使用 8001。若单独在 8000 启动 9B，请同步覆盖本地模型 base_url 和探针端口。使用 4B 时，将探针端口改为 8000，模型 ID 和 profile 换成 `DEV-4B` 与 `config/profiles/local-dev-4b.json`。两个 profile 沿用应用的本地路由键，实际请求各自的 DEV 模型。Reviewer 最多预留 2,048 个输出 token。接入后可继续使用项目原来的 CLI 或 Web 入口。
