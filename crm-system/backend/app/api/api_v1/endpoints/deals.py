from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_deal import deal as crud_deal
from app.schemas.deal import Deal, DealCreate, DealUpdate

router = APIRouter()

@router.get("/", response_model=List[Deal])
async def read_deals(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve deals.
    """
    deals = await crud_deal.get_multi(db, skip=skip, limit=limit)
    return deals

@router.post("/", response_model=Deal)
async def create_deal(
    *,
    db: AsyncSession = Depends(deps.get_db),
    deal_in: DealCreate,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new deal.
    """
    deal = await crud_deal.create(db, obj_in=deal_in, owner_id=current_user.id)
    return deal

@router.put("/{id}", response_model=Deal)
async def update_deal(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    deal_in: DealUpdate,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a deal.
    """
    deal = await crud_deal.get(db, id=id)
    if not deal:
        raise HTTPException(status_code=404, detail="Deal not found")
    deal = await crud_deal.update(db, db_obj=deal, obj_in=deal_in)
    return deal

@router.get("/{id}", response_model=Deal)
async def read_deal(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get deal by ID.
    """
    deal = await crud_deal.get(db, id=id)
    if not deal:
        raise HTTPException(status_code=404, detail="Deal not found")
    return deal
