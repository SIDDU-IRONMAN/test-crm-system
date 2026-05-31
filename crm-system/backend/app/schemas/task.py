from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from datetime import date

class TaskBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[date] = None
    is_completed: Optional[bool] = False
    contact_id: Optional[UUID] = None

class TaskCreate(TaskBase):
    title: str

class TaskUpdate(TaskBase):
    pass

class TaskInDBBase(TaskBase):
    id: UUID
    owner_id: UUID

    class Config:
        from_attributes = True

class Task(TaskInDBBase):
    pass
