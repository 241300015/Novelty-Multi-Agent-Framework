"""Check a Novelty llama.cpp baseline through its OpenAI-compatible endpoint."""
import argparse
import base64
import json
import struct
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener
import zlib


DEFAULT_CONTEXT = 65536
LLAMA_CONTEXT_ALIGNMENT = 256


def red_png_data_url():
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    size = 96
    header = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    rows = (b"\x00" + b"\xff\x00\x00" * size) * size
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(rows))
        + chunk(b"IEND", b"")
    )
    return "data:image/png;base64," + base64.b64encode(png).decode("ascii")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(base_url, model, context):
    opener = build_opener(ProxyHandler({}))

    def request(path, body=None):
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json", "Authorization": "Bearer local"}
        try:
            with opener.open(Request(base_url + path, data=data, headers=headers), timeout=120) as result:
                return json.load(result)
        except HTTPError as error:
            detail = error.read(2000).decode("utf-8", errors="replace")
            raise ValueError(f"{path} HTTP {error.code}: {detail}") from error

    def chat(messages, **options):
        body = {
            "model": model,
            "messages": messages,
            "max_tokens": 96,
            "temperature": 0,
            **options,
        }
        return request("/chat/completions", body)["choices"][0]["message"]

    models = request("/models")["data"]
    served = next((entry for entry in models if entry["id"] == model), None)
    require(served is not None, f"当前模型 ID: {[entry['id'] for entry in models]}")
    actual_context = served.get("meta", {}).get("n_ctx")
    expected_context = (context + LLAMA_CONTEXT_ALIGNMENT - 1) // LLAMA_CONTEXT_ALIGNMENT * LLAMA_CONTEXT_ALIGNMENT
    require(actual_context == expected_context,
            f"当前上下文: {actual_context}，配置预期: {context}（对齐后 {expected_context}）")
    print(f"MODEL OK: {model}, context={context}, runtime={actual_context}", flush=True)

    text = chat([{"role": "user", "content": "Reply with the single word OK."}])
    require((text.get("content") or "").strip().rstrip(".") == "OK", f"文本结果: {text}")
    print("TEXT OK", flush=True)

    image = chat([{"role": "user", "content": [
        {"type": "image_url", "image_url": {"url": red_png_data_url()}},
        {"type": "text", "text": "What is the dominant color in the image? Reply in one word."},
    ]}])
    require((image.get("content") or "").strip().rstrip(".").lower() == "red", f"图片结果: {image}")
    print("VISION OK", flush=True)

    structured = chat(
        [{"role": "user", "content": "Return a JSON object with exactly one key status and value OK."}],
        response_format={"type": "json_object"},
    )
    require(json.loads(structured.get("content") or "") == {"status": "OK"}, f"JSON 结果: {structured}")
    print("JSON OK", flush=True)

    tools = [{"type": "function", "function": {
        "name": "read_demo_value",
        "description": "Read the value for the given demo label.",
        "parameters": {
            "type": "object", "properties": {"label": {"type": "string"}},
            "required": ["label"], "additionalProperties": False,
        },
    }}]
    messages = [{"role": "user", "content": (
        "Call read_demo_value with label sample. Once it returns, reply with its numeric value only."
    )}]
    picked = chat(messages, tools=tools, tool_choice="auto")
    calls = picked.get("tool_calls") or []
    require(len(calls) == 1, f"工具调用结果: {picked}")
    function = calls[0]["function"]
    require(function["name"] == "read_demo_value" and json.loads(function["arguments"]) == {"label": "sample"},
            f"工具参数: {function}")
    messages += [
        {"role": "assistant", "content": picked.get("content"), "tool_calls": calls},
        {"role": "tool", "tool_call_id": calls[0]["id"], "content": '{"value":42}'},
    ]
    finished = chat(messages, tools=tools, tool_choice="none")
    require(not finished.get("tool_calls") and (finished.get("content") or "").strip().rstrip(".") == "42",
            f"工具回传结果: {finished}")
    print("TOOL OK: auto, result, none", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=("DEV-4B", "DEV-9B"))
    parser.add_argument("--base-url", default="http://127.0.0.1:8000/v1")
    parser.add_argument("--context", type=int, default=DEFAULT_CONTEXT, help="覆盖默认上下文（65,536 token）")
    args = parser.parse_args()
    context = args.context
    if context <= 0:
        parser.error("--context 需为正整数。")
    try:
        check(args.base_url.rstrip("/"), args.model, context)
    except (OSError, URLError, ValueError, KeyError, IndexError) as error:
        parser.exit(1, f"FAIL: {error}\n")


if __name__ == "__main__":
    main()
