from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_feedback import feedback as crud_feedback
from app.schemas.feedback import Feedback, FeedbackCreate, FeedbackUpdate

router = APIRouter()

@router.get("/", response_model=List[Feedback])
async def read_feedbacks(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    feedbacks = await crud_feedback.get_multi(db, skip=skip, limit=limit)
    return feedbacks

@router.post("/", response_model=Feedback)
async def create_feedback(
    *,
    db: AsyncSession = Depends(deps.get_db),
    feedback_in: FeedbackCreate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    feedback = await crud_feedback.create(db, obj_in=feedback_in)
    return feedback
