from typing import Optional
from pydantic import BaseModel
from uuid import UUID

# Shared properties
class CompanyBase(BaseModel):
    name: Optional[str] = None
    website: Optional[str] = None
    industry: Optional[str] = None

# Properties to receive via API on creation
class CompanyCreate(CompanyBase):
    name: str

# Properties to receive via API on update
class CompanyUpdate(CompanyBase):
    pass

class CompanyInDBBase(CompanyBase):
    id: UUID

    class Config:
        from_attributes = True

# Additional properties to return via API
class Company(CompanyInDBBase):
    pass
