from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from app.models.lead import LeadStatus

# Shared properties
class LeadBase(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    company_name: Optional[str] = None
    status: Optional[LeadStatus] = LeadStatus.NEW
    source: Optional[str] = None
    notes: Optional[str] = None
    owner_id: Optional[UUID] = None

# Properties to receive via API on creation
class LeadCreate(LeadBase):
    first_name: str
    last_name: str
    email: str

# Properties to receive via API on update
class LeadUpdate(LeadBase):
    pass

class LeadInDBBase(LeadBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Additional properties to return via API
class Lead(LeadInDBBase):
    pass

# Custom schema for lead conversion
class LeadConvert(BaseModel):
    create_deal: bool = True
    deal_amount: float = 0.0
