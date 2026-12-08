"""论文查新可选 API 的任务生命周期测试。"""

from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from novelty_agent_framework.config import NoveltyWebSettings
from novelty_agent_framework.main import create_app
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.services import NoveltyWorkflowService
from novelty_agent_framework.services.jobs import InMemoryRunStore, RunStage
from novelty_agent_framework.workflows import NoveltyWorkflow

ROOT = Path(__file__).resolve().parents[1]


def load_example(name: str) -> dict:
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


def demo_app(tmp_path: Path):
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    return create_app(settings)


def test_novelty_health_and_run_lifecycle(tmp_path: Path) -> None:
    with TestClient(demo_app(tmp_path)) as client:
        health = client.get("/api/novelty/health")
        assert health.status_code == 200
        assert health.json()["status"] == "ready"
        assert health.json()["workflow"] == "demo"

        created = client.post(
            "/api/novelty/runs",
            json=load_example("paper.json"),
        )
        assert created.status_code == 202
        task_id = created.json()["task_id"]

        result = client.get(f"/api/novelty/runs/{task_id}")
        assert result.status_code == 200
        assert result.json()["status"] == "succeeded"
        assert result.json()["result"]["report"]["paper_id"] == "demo-paper-001"
        assert result.json()["progress"]["stage"] == "render_report"
        report = client.get(result.json()["report"]["preview_url"])
        assert report.status_code == 200
        assert report.headers["content-type"].startswith("text/markdown")


def test_api_validates_input_and_returns_not_found(tmp_path: Path) -> None:
    with TestClient(demo_app(tmp_path)) as novelty_client:
        invalid = novelty_client.post(
            "/api/novelty/runs", json={"title": "缺少字段"}
        )
        assert invalid.status_code == 422
        assert novelty_client.get("/api/novelty/runs/not-found").status_code == 404


def test_only_current_task_api_is_started(tmp_path: Path) -> None:
    app = demo_app(tmp_path)
    with TestClient(app) as client:
        assert not hasattr(app.state, "pdf_runs")
        assert client.get("/api/novelty/health").status_code == 200
        assert client.get("/api/health").status_code == 404
        assert "/api/runs" not in app.openapi()["paths"]
        assert client.post("/api/runs").status_code in {404, 405}
        assert client.get("/api/runs/unknown").status_code == 404


def test_static_frontend_uses_current_health_api(tmp_path: Path) -> None:
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text("<h1>Novelty</h1>", encoding="utf-8")
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path / "runs")
    with TestClient(create_app(settings, static_root=dist)) as client:
        assert "Novelty" in client.get("/").text
        assert client.get("/api/novelty/health").json()["status"] == "ready"


def test_real_pdf_processing_enters_current_task_api(tmp_path: Path) -> None:
    import pymupdf
    from novelty_agent_framework.processing import DefaultPaperProcessor

    with pymupdf.open() as document:
        page = document.new_page()
        page.insert_text((72, 72), "Novelty test paper. A method for graph learning.")
        pdf = document.tobytes()
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    service = NoveltyWorkflowService(
        workflow_factory=lambda root: NoveltyWorkflow.default(output_root=root),
        processor=DefaultPaperProcessor(parser="text", min_chars_per_page=1),
        runs_root=tmp_path,
    )
    with TestClient(create_app(settings, service=service)) as client:
        created = client.post("/api/novelty/runs/files",
                              files={"paper": ("paper.pdf", pdf, "application/pdf")})
        assert created.status_code == 202
        task_id = created.json()["task_id"]
        snapshot = client.get(f"/api/novelty/runs/{task_id}").json()
        assert snapshot["status"] == "succeeded"
        preview = client.get(snapshot["report"]["preview_url"])
        download = client.get(snapshot["report"]["downloads"]["md"])
        assert preview.status_code == download.status_code == 200
        rendered_reports = list((tmp_path / task_id).glob("*/report/*-concise.md"))
        assert len(rendered_reports) == 1
        assert preview.content == download.content == rendered_reports[0].read_bytes()
        full_reports = [p for p in (tmp_path / task_id).glob("*/report/*.md") if not p.name.endswith("-concise.md")]
        assert len(full_reports) == 1
        assert snapshot["report"]["full_preview_url"] and snapshot["report"]["full_download_url"]
        full_preview = client.get(snapshot["report"]["full_preview_url"])
        full_download = client.get(snapshot["report"]["full_download_url"])
        assert full_preview.status_code == full_download.status_code == 200
        assert full_preview.content == full_download.content == full_reports[0].read_bytes()
        reader = client.get(f"/api/novelty/runs/{task_id}?view=reader").json()
        assert reader["result"] is None and snapshot["result"] is not None
        concise = client.get(reader["report"]["concise_url"])
        assert concise.status_code == 200
        assert concise.headers["content-type"] == "application/json"
        assert concise.content == rendered_reports[0].with_suffix(".json").read_bytes()
        report = concise.json()
        assert report["schema_version"] == 1 and report["title"] in preview.text
        assert report["points"] and all(p["claim"] in preview.text for p in report["points"])
        assert client.get("/api/novelty/runs/unknown/report/concise").status_code == 404
        paper = json.loads((tmp_path / task_id / "paper-input.json").read_text())
        assert "graph learning" in paper["full_text"]


def test_real_mode_fails_closed_without_credentials(tmp_path: Path, monkeypatch) -> None:
    for name in ("LOCAL_VLLM_API_KEY", "SILICONFLOW_API_KEY", "DEEPSEEK_API_KEY", "OPENAI_API_KEY",
                 "NOVELTY_API_KEY", "LLM_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    settings = NoveltyWebSettings(workflow_mode="real", runs_root=tmp_path)
    with TestClient(create_app(settings)) as client:
        health = client.get("/api/novelty/health")
        assert health.json()["status"] == "degraded"
        assert health.json()["workflow"] == "unavailable"
        unavailable = client.get("/api/novelty/runs/not-found")
        assert unavailable.status_code == 503
        assert unavailable.json()["detail"]["code"] == "workflow_unavailable"


def test_progress_shows_actual_research_stage_during_supplement() -> None:
    store = InMemoryRunStore()
    task_id = store.create().task_id
    store.mark_running(task_id, stage=RunStage.RESEARCH)
    store.mark_progress(task_id, RunStage.VALIDATE_EVIDENCE, round=1)
    snapshot = store.mark_progress(task_id, RunStage.RESEARCH, round=2)
    assert snapshot.progress is not None
    assert snapshot.progress.stage is RunStage.RESEARCH
    assert snapshot.progress.round == 2


class FakeProcessor:
    def process(self, _path: Path, *, paper_id: str) -> PaperInput:
        return PaperInput(paper_id=paper_id, title="上传论文", full_text="正文")

    def to_paper_input(self, document: PaperInput) -> PaperInput:
        return document


def test_file_run_and_references_boundary(tmp_path: Path) -> None:
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    service = NoveltyWorkflowService(
        workflow_factory=lambda root: NoveltyWorkflow.default(output_root=root),
        processor=FakeProcessor(),
        runs_root=tmp_path,
    )
    with TestClient(create_app(settings, service=service)) as client:
        rejected = client.post(
            "/api/novelty/runs/files",
            files=[
                ("paper", ("paper.pdf", b"%PDF-1.4\n", "application/pdf")),
                ("references", ("ref.txt", b"reference", "text/plain")),
            ],
        )
        assert rejected.status_code == 422
        assert rejected.json()["detail"]["code"] == "references_not_supported"

        created = client.post(
            "/api/novelty/runs/files",
            files={"paper": ("paper.pdf", b"%PDF-1.4\n", "application/pdf")},
        )
        assert created.status_code == 202
        task_id = created.json()["task_id"]
        snapshot = client.get(f"/api/novelty/runs/{task_id}").json()
        assert snapshot["status"] == "succeeded"
        assert snapshot["report"]["available_formats"] == ["md"]

        invalid = client.post(
            "/api/novelty/runs/files",
            files={"paper": ("paper.pdf", b"not a pdf", "application/pdf")},
        )
        assert invalid.status_code == 422
        assert invalid.json()["detail"]["code"] == "invalid_pdf_signature"


def test_same_file_submission_id_does_not_start_second_business_run(tmp_path: Path) -> None:
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    service = NoveltyWorkflowService(
        workflow_factory=lambda root: NoveltyWorkflow.default(output_root=root),
        processor=FakeProcessor(), runs_root=tmp_path,
    )
    executions: list[str] = []

    async def count_execution(task_id: str, _path: Path) -> None:
        executions.append(task_id)

    service.execute_file = count_execution  # type: ignore[method-assign]
    with TestClient(create_app(settings, service=service)) as client:
        def submit(content: bytes):
            return client.post("/api/novelty/runs/files",
                headers={"X-Submission-Id": "same-user-intent"},
                files={"paper": ("paper.pdf", content, "application/pdf")})

        first = submit(b"%PDF-1.4\nfirst")
        repeat = submit(b"%PDF-1.4\nfirst")
        assert first.status_code == repeat.status_code == 202
        assert first.json()["task_id"] == repeat.json()["task_id"]
        assert executions == [first.json()["task_id"]]
        assert len(list(tmp_path.glob("*/input/paper.pdf"))) == 1
        conflict = submit(b"%PDF-1.4\nother")
        assert conflict.status_code == 409
        assert conflict.json()["detail"]["code"] == "submission_conflict"
        assert executions == [first.json()["task_id"]]


def test_file_upload_rejects_empty_oversize_mime_and_multiple_papers(tmp_path: Path) -> None:
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    service = NoveltyWorkflowService(
        workflow_factory=lambda root: NoveltyWorkflow.default(output_root=root),
        processor=FakeProcessor(), runs_root=tmp_path, max_upload_bytes=10,
    )
    with TestClient(create_app(settings, service=service)) as client:
        cases = [
            ([('paper', ('paper.pdf', b'', 'application/pdf'))], 'empty_file'),
            ([('paper', ('paper.pdf', b'%PDF-1.4\n123', 'application/pdf'))], 'file_too_large'),
            ([('paper', ('paper.pdf', b'%PDF-1.4', 'text/plain'))], 'mime_mismatch'),
            ([('paper', ('a.pdf', b'%PDF-1.4', 'application/pdf')),
              ('paper', ('b.pdf', b'%PDF-1.4', 'application/pdf'))], 'single_pdf_required'),
        ]
        for files, code in cases:
            response = client.post('/api/novelty/runs/files', files=files)
            assert response.status_code in {413, 422}
            assert response.json()['detail']['code'] == code
        assert not list(tmp_path.glob('*/input/paper.pdf'))


def test_dual_report_variant_endpoints_and_reader_view(tmp_path: Path) -> None:
    store = InMemoryRunStore()
    snapshot = store.create()
    task_id = snapshot.task_id
    run_dir = tmp_path / task_id
    report_dir = run_dir / "paper" / "report"
    report_dir.mkdir(parents=True)
    concise_md = report_dir / "paper-concise.md"
    concise_json = report_dir / "paper-concise.json"
    full_md = report_dir / "paper-report.md"
    concise_md.write_text("# 简版报告\n\n摘要内容", encoding="utf-8", newline="\n")
    concise_json.write_text(json.dumps({
        "schema_version": 1, "title": "测试论文", "title_en": None, "compiled_on": "2026-12-09",
        "purpose": "目的", "technical_summary": "要点", "scope": "范围",
        "search": {"sources": ["arXiv"], "terms": ["graph"], "planned_queries": [], "metadata_sources": [], "metadata_note": ""},
        "references": [], "points": [], "comparison_scope": "范围", "limitations": [], "generation_note": "说明",
    }), encoding="utf-8")
    full_md.write_text("# 完整查新报告\n\n包含全部检索过程与证据卡。", encoding="utf-8", newline="\n")

    from novelty_agent_framework.services.jobs import RunReport

    base = f"/api/novelty/runs/{task_id}/report"
    store.mark_succeeded(
        task_id,
        {"report": {"paper_id": "paper", "conclusions": []}},
        report=RunReport(
            available_formats=["md"],
            preview_url=f"{base}?disposition=inline",
            concise_url=f"{base}/concise",
            full_preview_url=f"{base}?variant=full&disposition=inline",
            full_download_url=f"{base}?variant=full&disposition=attachment",
            has_incomplete_reviews=False,
            downloads={"md": f"{base}?disposition=attachment"},
            corrections_url=f"/api/novelty/runs/{task_id}/corrections",
        ),
        report_path=concise_md,
        full_report_path=full_md,
    )
    settings = NoveltyWebSettings(workflow_mode="demo", runs_root=tmp_path)
    service = NoveltyWorkflowService(
        workflow_factory=lambda root: NoveltyWorkflow.default(output_root=root),
        runs_root=tmp_path,
        store=store,
    )
    with TestClient(create_app(settings, service=service)) as client:
        full_snap = client.get(f"/api/novelty/runs/{task_id}").json()
        reader_snap = client.get(f"/api/novelty/runs/{task_id}?view=reader").json()
        assert full_snap["result"] is not None
        assert reader_snap["result"] is None
        assert reader_snap["report"]["concise_url"] == f"{base}/concise"
        assert reader_snap["report"]["full_preview_url"] == f"{base}?variant=full&disposition=inline"
        assert reader_snap["report"]["full_download_url"] == f"{base}?variant=full&disposition=attachment"

        assert client.get(reader_snap["report"]["concise_url"]).json()["title"] == "测试论文"
        assert client.get(reader_snap["report"]["preview_url"]).text == "# 简版报告\n\n摘要内容"
        full_resp = client.get(reader_snap["report"]["full_preview_url"])
        assert full_resp.status_code == 200
        assert full_resp.text == "# 完整查新报告\n\n包含全部检索过程与证据卡。"
        full_dl = client.get(reader_snap["report"]["full_download_url"])
        assert full_dl.status_code == 200
        assert "attachment" in full_dl.headers["content-disposition"]
        assert full_dl.text == "# 完整查新报告\n\n包含全部检索过程与证据卡。"
