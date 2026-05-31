from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from datetime import date
from decimal import Decimal
from app.models.deal import DealStage

# Shared properties
class DealBase(BaseModel):
    title: Optional[str] = None
    amount: Optional[Decimal] = None
    stage: Optional[DealStage] = DealStage.LEAD
    expected_close_date: Optional[date] = None
    company_id: Optional[UUID] = None
    contact_id: Optional[UUID] = None

# Properties to receive via API on creation
class DealCreate(DealBase):
    title: str

# Properties to receive via API on update
class DealUpdate(DealBase):
    pass

class DealInDBBase(DealBase):
    id: UUID
    owner_id: UUID

    class Config:
        from_attributes = True

# Additional properties to return via API
class Deal(DealInDBBase):
    pass
