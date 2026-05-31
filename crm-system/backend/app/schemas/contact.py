from typing import Optional
from pydantic import BaseModel, EmailStr
from uuid import UUID
from app.schemas.company import Company

# Shared properties
class ContactBase(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company_id: Optional[UUID] = None

# Properties to receive via API on creation
class ContactCreate(ContactBase):
    first_name: str
    last_name: str
    email: EmailStr

# Properties to receive via API on update
class ContactUpdate(ContactBase):
    pass

class ContactInDBBase(ContactBase):
    id: UUID
    owner_id: UUID

    class Config:
        from_attributes = True

# Additional properties to return via API
class Contact(ContactInDBBase):
    company: Optional[Company] = None
