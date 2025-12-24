# app/api/tasks.py
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.tasks_schemas import CreateTaskRequest, CreateTaskResponse, TaskResponse
from app.services.tasks import TaskService  # 你需要在 services 层提供这个接口/实现


router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_task_service() -> TaskService:
    """
    Day 2: you can return a singleton in-memory service.
    Later: replace with DB-backed implementation via dependency injection.
    """
    return TaskService.get_default()  # 你在 TaskService 里实现一个默认实例（in-memory）


@router.post("", response_model=CreateTaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    body: CreateTaskRequest,
    svc: TaskService = Depends(get_task_service),
) -> CreateTaskResponse:
    task = svc.create_task(task_type=body.type, task_input=body.input, metadata=body.metadata)
    return CreateTaskResponse(task_id=task.id, status=task.status)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: str,
    svc: TaskService = Depends(get_task_service),
) -> TaskResponse:
    task = svc.get_task(task_id)
    if task is None:
        # Day 2 最简单先用 HTTPException；Day 2/3 你会用全局异常处理统一成错误 schema
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )

    return TaskResponse(
        id=task.id,
        type=task.type,
        status=task.status,
        created_at=task.created_at,
        updated_at=task.updated_at,
        result=task.result,
        error=task.error,
    )
