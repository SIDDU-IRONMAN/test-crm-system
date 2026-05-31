from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_activity import activity as crud_activity
from app.schemas.activity import Activity, ActivityCreate, ActivityUpdate

router = APIRouter()

@router.get("/", response_model=List[Activity])
async def read_activities(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve activities.
    """
    activities = await crud_activity.get_multi(db, skip=skip, limit=limit)
    return activities

@router.post("/", response_model=Activity)
async def create_activity(
    *,
    db: AsyncSession = Depends(deps.get_db),
    activity_in: ActivityCreate,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new activity.
    """
    activity = await crud_activity.create(db, obj_in=activity_in, user_id=current_user.id)
    return activity
