from typing import Optional
from pydantic import BaseModel
from uuid import UUID
from app.models.ticket import TicketStatus, TicketPriority

class TicketBase(BaseModel):
    subject: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TicketStatus] = TicketStatus.OPEN
    priority: Optional[TicketPriority] = TicketPriority.MEDIUM
    contact_id: Optional[UUID] = None

class TicketCreate(TicketBase):
    subject: str
    contact_id: UUID

class TicketUpdate(TicketBase):
    assigned_to_id: Optional[UUID] = None

class TicketInDBBase(TicketBase):
    id: UUID
    assigned_to_id: Optional[UUID] = None

    class Config:
        from_attributes = True

class Ticket(TicketInDBBase):
    pass
