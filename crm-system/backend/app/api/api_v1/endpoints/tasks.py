from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_task import task as crud_task
from app.schemas.task import Task, TaskCreate, TaskUpdate

router = APIRouter()

@router.get("/", response_model=List[Task])
async def read_tasks(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    tasks = await crud_task.get_multi(db, skip=skip, limit=limit)
    return tasks

@router.post("/", response_model=Task)
async def create_task(
    *,
    db: AsyncSession = Depends(deps.get_db),
    task_in: TaskCreate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    task = await crud_task.create(db, obj_in=task_in, owner_id=current_user.id)
    return task

@router.put("/{id}", response_model=Task)
async def update_task(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    task_in: TaskUpdate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    task = await crud_task.get(db, id=id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task = await crud_task.update(db, db_obj=task, obj_in=task_in)
    return task
