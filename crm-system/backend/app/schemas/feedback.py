from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class FeedbackBase(BaseModel):
    rating: Optional[int] = None
    comment: Optional[str] = None
    contact_id: Optional[UUID] = None

class FeedbackCreate(FeedbackBase):
    rating: int
    contact_id: UUID

class FeedbackUpdate(FeedbackBase):
    pass

class FeedbackInDBBase(FeedbackBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True

class Feedback(FeedbackInDBBase):
    pass
