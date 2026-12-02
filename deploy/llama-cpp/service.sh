#!/usr/bin/env bash
set -euo pipefail
umask 077

root=$(cd -- "$(dirname -- "$0")" && pwd -P)
session=novelty-llm
target="=$session"
log_dir="$root/logs"
log_file="$log_dir/llama-server.log"
launcher="$root/llama-cuda-sm75/serve.sh"

fail() {
    printf '%s\n' "$*" >&2
    exit 1
}

session_option() {
    local id
    id=$(tmux display-message -p -t "$target:model.0" '#{session_id}' 2>/dev/null) || return 1
    tmux show-options -qv -t "$id" "$1" 2>/dev/null
}

managed_session() {
    [[ $(session_option @novelty_root) == "$root" ]]
}

valid_port() {
    [[ $1 =~ ^[1-9][0-9]{0,4}$ ]] && (( $1 <= 65535 ))
}

listening() {
    local sockets
    sockets=$(ss -Hltn "sport = :$1") || fail '无法检查监听端口。'
    [[ -n $sockets ]]
}

api_model() {
    curl --noproxy '*' -fsS --max-time 2 "http://127.0.0.1:$1/v1/models" 2>/dev/null |
        python3 -c 'import json, sys; print(json.load(sys.stdin)["data"][0]["id"])' 2>/dev/null
}

lock_service() {
    mkdir -p -- "$log_dir"
    exec 9>"$log_dir/service.lock"
    flock -x 9
}

wait_ready() {
    local port=$1 model=$2 deadline=$((SECONDS + 90))
    while (( SECONDS < deadline )); do
        managed_session || fail "服务已退出。查看日志 $log_file"
        if [[ $(api_model "$port") == "$model" ]]; then
            printf 'RUNNING: %s\nAPI OK: %s  http://127.0.0.1:%s/v1\n' "$session" "$model" "$port"
            return
        fi
        sleep 1
    done
    fail "等待 $model 就绪超时。查看日志 $log_file"
}

start() {
    local model=${1:-DEV-9B}
    local port=${NOVELTY_LLM_PORT:-8000} context
    local gpu=${CUDA_VISIBLE_DEVICES:-1} model_file id
    [[ $# -le 1 ]] || fail '用法 ./start.sh [DEV-4B|DEV-9B]'
    case "$model" in
        DEV-4B) model_file=Qwen3.5-4B-Q8_0.gguf ;;
        DEV-9B) model_file=Qwen3.5-9B-Q4_K_M.gguf ;;
        *) fail '模型请选择 DEV-4B 或 DEV-9B。' ;;
    esac
    valid_port "$port" || fail 'NOVELTY_LLM_PORT 需为 1 到 65535。'
    context=${NOVELTY_LLM_CONTEXT:-65536}
    [[ $context =~ ^[1-9][0-9]*$ ]] || fail 'NOVELTY_LLM_CONTEXT 需为正整数。'
    [[ $gpu =~ ^[0-9]+$ || $gpu =~ ^GPU-[0-9a-fA-F-]+$ ]] || fail '请指定单张 GPU 的编号或 UUID。'
    [[ -r $launcher && -r $root/$model/$model_file && -r $root/$model/mmproj-F16.gguf ]] ||
        fail "找不到 $model 的模型、视觉投影或 llama.cpp 启动脚本。"

    lock_service
    if tmux has-session -t "$target" 2>/dev/null; then
        managed_session || fail "tmux 会话名称 $session 已被占用。"
        [[ $(session_option @novelty_model) == "$model" && $(session_option @novelty_port) == "$port" &&
           $(session_option @novelty_context) == "$context" && $(session_option @novelty_gpu) == "$gpu" ]] ||
            fail '服务已用另一套配置启动。切换前请先执行 ./stop.sh。'
    else
        if listening "$port"; then
            fail "端口 $port 已被占用。请在原启动窗口停止手动运行的实例后再启动。"
        fi
        id=$(tmux new-session -d -P -F '#{session_id}' -s "$session" -n model -c "$root" \
            bash "$root/service.sh" run "$model" "$port" "$context" "$gpu" 9>&-) ||
            fail "无法启动 tmux 会话。查看日志 $log_file"
        tmux set-option -t "$id" @novelty_root "$root" \; \
            set-option -t "$id" @novelty_model "$model" \; \
            set-option -t "$id" @novelty_port "$port" \; \
            set-option -t "$id" @novelty_context "$context" \; \
            set-option -t "$id" @novelty_gpu "$gpu" || fail "启动进程已退出。查看日志 $log_file"
    fi
    flock -u 9
    wait_ready "$port" "$model"
}

status() {
    local port=${NOVELTY_LLM_PORT:-8000} model current
    if managed_session; then
        port=$(session_option @novelty_port)
        model=$(session_option @novelty_model)
        printf 'RUNNING: %s  %s\n' "$session" "$model"
        if [[ $(api_model "$port") == "$model" ]]; then
            printf 'API OK: %s  http://127.0.0.1:%s/v1\n' "$model" "$port"
            return
        fi
        fail "API NOT READY。查看日志 $log_file"
    fi
    valid_port "$port" || fail 'NOVELTY_LLM_PORT 需为 1 到 65535。'
    if current=$(api_model "$port"); then
        fail "端口 $port 的 API 正在服务 $current，请在原启动窗口管理该进程。"
    fi
    fail "STOPPED: $session"
}

stop() {
    lock_service
    if ! managed_session; then
        local port=${NOVELTY_LLM_PORT:-8000}
        valid_port "$port" || fail 'NOVELTY_LLM_PORT 需为 1 到 65535。'
        if tmux has-session -t "$target" 2>/dev/null || listening "$port"; then
            fail '现有进程由原启动窗口或其他会话管理。'
        fi
        printf 'STOPPED: %s\n' "$session"
        return
    fi

    tmux send-keys -t "$target:model.0" C-c
    local deadline=$((SECONDS + 15))
    while managed_session; do
        (( SECONDS < deadline )) || fail "服务停止超时。查看日志 $log_file"
        sleep 1
    done
    printf 'STOPPED: %s\n' "$session"
}

run() {
    export NOVELTY_LLM_PORT="$2" NOVELTY_LLM_CONTEXT="$3" CUDA_VISIBLE_DEVICES="$4"
    export LLAMA_ARG_CHAT_TEMPLATE_KWARGS='{"enable_thinking":false}'
    bash "$launcher" "$1" 2>&1 | tee -a "$log_file"
}

case "${1:-}" in
    start) shift; start "$@" ;;
    status) status ;;
    stop) stop ;;
    run) shift; run "$@" ;;
    *) fail '用法 ./start.sh [DEV-4B|DEV-9B]、./status.sh 或 ./stop.sh。' ;;
esac
