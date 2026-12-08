"""论文查新任务 API。"""

from typing import Literal

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    File,
    Header,
    HTTPException,
    Query,
    Request,
    UploadFile,
    status,
)
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, StrictBool

from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.schemas.concise import ConciseReport
from novelty_agent_framework.services.jobs import RunSnapshot

from ..services import NoveltyWorkflowService, UploadValidationError

router = APIRouter(prefix="/runs", tags=["novelty-runs"])


def get_novelty_workflow_service(request: Request) -> NoveltyWorkflowService:
    service = getattr(request.app.state, "workflow_service", None)
    if service is None:
        raise HTTPException(
            status_code=503,
            detail={
                "code": "workflow_unavailable",
                "message": "真实查新工作流尚未配置完成。",
            },
        )
    return service


@router.post("", response_model=RunSnapshot, status_code=status.HTTP_202_ACCEPTED)
async def create_run(
    paper: PaperInput,
    background_tasks: BackgroundTasks,
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> RunSnapshot:
    snapshot = service.create_run()
    background_tasks.add_task(service.execute, snapshot.task_id, paper)
    return snapshot


@router.post(
    "/files", response_model=RunSnapshot, status_code=status.HTTP_202_ACCEPTED
)
async def create_file_run(
    request: Request,
    background_tasks: BackgroundTasks,
    paper: UploadFile = File(...),
    references: list[UploadFile] | None = File(default=None),
    submission_id: str | None = Header(default=None, alias="X-Submission-Id", min_length=1, max_length=128),
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> RunSnapshot:
    if references:
        for reference in references:
            await reference.close()
        await paper.close()
        raise HTTPException(
            status_code=422,
            detail={
                "code": "references_not_supported",
                "message": "参考文献上传尚未开放。",
            },
        )
    items = list((await request.form()).multi_items())
    if len(items) != 1 or items[0][0] != "paper":
        await paper.close()
        raise HTTPException(status_code=422, detail={
            "code": "single_pdf_required", "message": "必须且只能上传一个 paper 字段的 PDF。",
        })
    try:
        snapshot, path, created = await service.create_file_run(paper, submission_id=submission_id)
    except UploadValidationError as exc:
        raise HTTPException(
            status_code=exc.status_code,
            detail={"code": exc.code, "message": exc.message},
        ) from exc
    if created:
        background_tasks.add_task(service.execute_file, snapshot.task_id, path)
    return snapshot


@router.get("/{task_id}", response_model=RunSnapshot)
async def get_run(
    task_id: str,
    view: Literal["full", "reader"] = "full",
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> RunSnapshot:
    snapshot = service.get_run(task_id, reader_view=view == "reader")
    if snapshot is None:
        raise HTTPException(status_code=404, detail="查新任务不存在")
    return snapshot


@router.get("/{task_id}/corrections", response_model=dict)
async def get_corrections(
    task_id: str,
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> dict:
    index = service.get_corrections(task_id)
    if index is None:
        raise HTTPException(status_code=404, detail="纠错索引不存在")
    return index


class ModelSwitchDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    request_id: str
    allowed: StrictBool


@router.post("/{task_id}/model-switch", response_model=RunSnapshot)
async def decide_model_switch(
    task_id: str,
    decision: ModelSwitchDecision,
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> RunSnapshot:
    if service.get_run(task_id) is None:
        raise HTTPException(status_code=404, detail="查新任务不存在")
    try:
        return service.decide_model_switch(task_id, decision.request_id, decision.allowed)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/{task_id}/report/concise", response_model=ConciseReport)
def get_concise_report(
    task_id: str,
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> FileResponse:
    path = service.get_concise_report(task_id)
    if path is None:
        raise HTTPException(status_code=404, detail="简版报告数据不存在")
    return FileResponse(path, media_type="application/json")


@router.get("/{task_id}/report", response_class=FileResponse)
async def get_report(
    task_id: str,
    disposition: Literal["inline", "attachment"] = Query(default="inline"),
    variant: Literal["default", "concise", "full"] = Query(default="default"),
    service: NoveltyWorkflowService = Depends(get_novelty_workflow_service),
) -> FileResponse:
    resource = service.get_report(task_id, variant=variant)
    if resource is None:
        raise HTTPException(status_code=404, detail="查新报告不存在")
    path, filename = resource
    return FileResponse(
        path,
        media_type="text/markdown",
        filename=filename,
        content_disposition_type=disposition,
    )
