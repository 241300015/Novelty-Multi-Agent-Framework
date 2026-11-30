"""Read aggregate vLLM telemetry only while P3 is active."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import time
import urllib.request

from scripts.cross_domain.freeze import LAB_URL
from scripts.cross_domain.schedule import environment

PHASE = "P3"
SCHEDULER = Path("outputs/cross-domain/scheduler-events.jsonl")
OUT = Path("outputs/cross-domain-controller/p3-vllm-metrics.jsonl")
SERIES = {
    "vllm:num_requests_running",
    "vllm:num_requests_waiting",
    "vllm:num_requests_swapped",
    "vllm:gpu_cache_usage_perc",
    "vllm:generation_tokens_total",
}
for name in ("request_queue_time_seconds", "time_to_first_token_seconds",
             "request_prefill_time_seconds", "e2e_request_latency_seconds"):
    SERIES.update({f"vllm:{name}_count", f"vllm:{name}_sum"})

def stage_events():
    if SCHEDULER.is_file():
        for line in SCHEDULER.read_text().splitlines():
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if entry.get("phase") == PHASE:
                yield entry["event"]

def sample(opener, request):
    row = {"observed_at_utc": datetime.now(timezone.utc).isoformat()}
    try:
        with opener.open(request, timeout=6) as response:
            row["http_status"] = response.status
            metrics = {}
            for line in response.read(1_000_000).decode(errors="replace").splitlines():
                if not line or line.startswith("#"):
                    continue
                name, val = line.rsplit(None, 1)
                name = name.split("{", 1)[0]
                if name in SERIES:
                    metrics[name] = metrics.get(name, 0.0) + float(val)
        row["metrics"] = metrics
    except Exception as error:
        row["error_class"] = type(error).__name__
    with OUT.open("a", encoding="utf8") as file:
        file.write(json.dumps(row, sort_keys=True) + "\n")
        file.flush()
        os.fsync(file.fileno())

def main():
    while "phase_started" not in set(stage_events()):
        time.sleep(4)
    key = environment(PHASE, Path(sys.argv[1]))["LOCAL_VLLM_API_KEY"]
    request = urllib.request.Request(LAB_URL.removesuffix("/v1") + "/metrics",
                                     headers={"Authorization": "Bearer " + key})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    while True:
        ended = "phase_ended" in set(stage_events())
        sample(opener, request)
        if ended:
            return
        time.sleep(24)

if __name__ == "__main__":
    main()
