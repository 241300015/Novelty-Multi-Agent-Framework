"""Reader calls in legacy files or stage-local Compact Trace streams."""

import json

from ..runtime_trace import read_trace


def reader_records(runtime_root, run_id, errors, *, review_checks=None):
    for run in sorted(runtime_root.glob("*")):
        if run_id is not None and run.name != run_id:
            continue
        for path in sorted((run / "tools").glob("*_reader.json")):
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(payload, dict):
                    raise ValueError("invalid reader record")
                yield path, payload
            except (OSError, ValueError) as exc:
                errors.append(f"Invalid reader record {path.name}: {type(exc).__name__}")
        found_check = False
        for path in sorted((run / "traces").glob("*.jsonl")):
            try:
                for event in read_trace(path, restore_requests=False):
                    if event["type"] == "tool.end" and event["data"]["tool_name"] == "reader":
                        yield path, event["data"]
                    if (review_checks is not None and event["type"] == "stage.end"
                            and event["data"].get("stage_name") == "review_evidence"
                            and isinstance(event["data"].get("reviewer_check"), dict)):
                        found_check = True
                        review_checks.append((path, event["data"]["reviewer_check"]))
            except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
                errors.append(f"Invalid tool trace {path.name}: {type(exc).__name__}")
        # Earlier compact runs stored the adjudication checks only in their summary.
        summary = run / "summary.json"
        if (review_checks is not None and not found_check and (run / "traces").is_dir()
                and summary.is_file()):
            try:
                checks = json.loads(summary.read_text(encoding="utf-8")).get(
                    "reviewer_information_adjudication_checks", [])
                review_checks.extend((summary, c) for c in checks if isinstance(c, dict))
            except (OSError, ValueError, TypeError, AttributeError) as exc:
                errors.append(f"Invalid trace summary: {type(exc).__name__}")
