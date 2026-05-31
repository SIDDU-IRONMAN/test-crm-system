from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_contact import contact as crud_contact
from app.schemas.contact import Contact, ContactCreate, ContactUpdate

router = APIRouter()

@router.get("/", response_model=List[Contact])
async def read_contacts(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve contacts.
    """
    contacts = await crud_contact.get_multi(db, skip=skip, limit=limit)
    return contacts

@router.post("/", response_model=Contact)
async def create_contact(
    *,
    db: AsyncSession = Depends(deps.get_db),
    contact_in: ContactCreate,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new contact.
    """
    contact = await crud_contact.create(db, obj_in=contact_in, owner_id=current_user.id)
    return contact

@router.get("/{id}", response_model=Contact)
async def read_contact(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get contact by ID.
    """
    contact = await crud_contact.get(db, id=id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return contact

@router.put("/{id}", response_model=Contact)
async def update_contact(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    contact_in: ContactUpdate,
    current_user = Depends(deps.get_current_active_admin),
) -> Any:
    """
    Update a contact. (Admin only)
    """
    contact = await crud_contact.get(db, id=id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    contact = await crud_contact.update(db, db_obj=contact, obj_in=contact_in)
    return contact

@router.delete("/{id}", response_model=Contact)
async def delete_contact(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user = Depends(deps.get_current_active_admin),
) -> Any:
    """
    Delete a contact. (Admin only)
    """
    contact = await crud_contact.get(db, id=id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    contact = await crud_contact.remove(db, id=id)
    return contact
