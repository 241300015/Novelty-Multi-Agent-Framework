"""Capture Track A cloud-profile HTTP fixtures without any live calls."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import tempfile

from pytest import MonkeyPatch

from backend.env import ChatMessage, ModelCallOptions
from novelty_agent_framework.config import build_workflow, load_application_config
from novelty_agent_framework.config.experiment import freeze_config
from novelty_agent_framework.core.harness_status import STATUS_PREFIX, status_invocation
from test_context_admission import Response
from test_coordinator_json_robustness import _brief, _paper, _report_json, _review
from test_harness_status_v03 import _payload, _snapshot
from test_independent_search_routes import POINT, TASK, route_payload


def capture(profile: str, output_root: Path) -> dict:
    cfg = load_application_config(profile_path=Path("config/profiles") / f"{profile}.json", environ={})
    aliases = {role: getattr(cfg, role).model.alias for role in ("search_planner", "researcher", "coordinator")}
    requests = []
    replies = iter([
        _payload(content=json.dumps(route_payload())),
        _payload(content='{"decision":"retain evidence bounds"}'),
        _payload(content=_report_json()),
    ])

    def respond(request, **_):
        requests.append(json.loads(request.data))
        return Response(next(replies))

    with MonkeyPatch.context() as patch:
        for alias in set(aliases.values()):
            patch.setenv(cfg.models[alias].api_key_env, "fixture-only")
        patch.setattr("urllib.request.urlopen", respond)
        workflow = build_workflow(cfg, output_root=output_root)
        services = workflow.services
        assert services.search_planner.plan(POINT, TASK).task_id == TASK.task_id
        with status_invocation(workflow.config.harness_status, role="researcher", task=TASK, run_id="p3-cloud"):
            result = services.task_researcher.model_client.complete(
                [ChatMessage("system", "Fixed Researcher fixture"), ChatMessage("user", "Check the current scope")],
                options=ModelCallOptions(response_format={"type": "json_object"},
                                         extra_body={"enable_thinking": True}),
            )
            assert json.loads(result.content)["decision"] == "retain evidence bounds"
            report = services.coordinator.synthesize_draft(
                _paper(), brief=_brief(), evidence=[], novelty_reviews=[_review()],
                rejected_evidence=[], insufficient_final_evidence_points=[],
            )
            assert [item.novelty_point_id for item in report.conclusions] == [POINT.point_id]
    planner, researcher, report = requests
    for role, request in zip(aliases, requests, strict=True):
        assert request["model"] == cfg.models[aliases[role]].model
        assert request["response_format"] == {"type": "json_object"}
        assert "json_schema" not in request
    assert _snapshot(planner)["role"] == "planner"
    assert _snapshot(researcher)["role"] == "researcher"
    assert not any(STATUS_PREFIX in str(m["content"]) for m in report["messages"])
    if profile == "private-cloud-workflow":
        assert researcher["thinking"] == {"type": "enabled"}
        assert "enable_thinking" not in researcher
    else:
        assert researcher["enable_thinking"] is True
        assert "thinking" not in researcher
    return {
        "configuration_sha256": freeze_config(cfg, entrypoint="paper_input")["effective_config_sha256"],
        "role_model_aliases": aliases,
        "requests": dict(zip(aliases, requests, strict=True)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="novelty-p3-cloud-wire-") as temp:
        result = {name: capture(name, Path(temp) / name)
                  for name in ("cloud-workflow", "private-cloud-workflow")}
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False, indent=2, sort_keys=True)
        out.write("\n")
    print("2 real configuration paths, 6 serialized requests, 0 live calls")


if __name__ == "__main__":
    main()
