from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_lead import lead as crud_lead
from app.schemas.lead import Lead, LeadCreate, LeadUpdate, LeadConvert

router = APIRouter()

@router.get("/", response_model=List[Lead])
async def read_leads(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve leads.
    """
    leads = await crud_lead.get_multi(db, skip=skip, limit=limit)
    return leads

@router.post("/", response_model=Lead)
async def create_lead(
    *,
    db: AsyncSession = Depends(deps.get_db),
    lead_in: LeadCreate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new lead.
    """
    # If owner_id is not set in lead_in, default it to current user
    if not lead_in.owner_id:
        lead_in.owner_id = current_user.id
    lead = await crud_lead.create(db, obj_in=lead_in)
    return lead

@router.get("/{id}", response_model=Lead)
async def read_lead(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get lead by ID.
    """
    lead = await crud_lead.get(db, id=id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.put("/{id}", response_model=Lead)
async def update_lead(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    lead_in: LeadUpdate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a lead.
    """
    lead = await crud_lead.get(db, id=id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    lead = await crud_lead.update(db, db_obj=lead, obj_in=lead_in)
    return lead

@router.delete("/{id}", response_model=Lead)
async def delete_lead(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a lead.
    """
    lead = await crud_lead.get(db, id=id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    lead = await crud_lead.remove(db, id=id)
    return lead

@router.post("/{id}/convert", response_model=Lead)
async def convert_lead(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    convert_in: LeadConvert,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Convert a lead to a contact, company, and optional deal.
    """
    lead = await crud_lead.get(db, id=id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    if lead.status == "Qualified":
        raise HTTPException(status_code=400, detail="Lead is already qualified and converted")
    
    lead = await crud_lead.convert_lead(db, db_obj=lead, convert_in=convert_in)
    return lead
