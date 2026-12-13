"""Print a reconstructed trace or one model call without invoking a model."""
import argparse
import json
from pathlib import Path

from novelty_agent_framework.runtime_trace import read_trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="one stage or workflow JSONL file")
    parser.add_argument("--call", help="e.g. llm_0001")
    args = parser.parse_args()
    found = False
    for event in read_trace(args.path):
        if args.call and event["data"].get("llm_call_id") != args.call:
            continue
        print(json.dumps(event, ensure_ascii=False))
        found = True
    if args.call and not found:
        parser.error("call not found in this stream")


if __name__ == "__main__":
    main()
