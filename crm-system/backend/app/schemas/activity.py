from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from app.models.activity import ActivityType

# Shared properties
class ActivityBase(BaseModel):
    type: Optional[ActivityType] = ActivityType.NOTE
    description: Optional[str] = None
    contact_id: Optional[UUID] = None
    deal_id: Optional[UUID] = None

# Properties to receive via API on creation
class ActivityCreate(ActivityBase):
    contact_id: UUID

# Properties to receive via API on update
class ActivityUpdate(ActivityBase):
    pass

class ActivityInDBBase(ActivityBase):
    id: UUID
    user_id: UUID
    timestamp: datetime

    class Config:
        from_attributes = True

# Additional properties to return via API
class Activity(ActivityInDBBase):
    pass
