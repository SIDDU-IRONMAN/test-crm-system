from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_company import company as crud_company
from app.schemas.company import Company, CompanyCreate, CompanyUpdate

router = APIRouter()

@router.get("/", response_model=List[Company])
async def read_companies(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve companies.
    """
    companies = await crud_company.get_multi(db, skip=skip, limit=limit)
    return companies

@router.post("/", response_model=Company)
async def create_company(
    *,
    db: AsyncSession = Depends(deps.get_db),
    company_in: CompanyCreate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new company.
    """
    company = await crud_company.create(db, obj_in=company_in)
    return company

@router.put("/{id}", response_model=Company)
async def update_company(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    company_in: CompanyUpdate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a company.
    """
    company = await crud_company.get(db, id=id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    company = await crud_company.update(db, db_obj=company, obj_in=company_in)
    return company

@router.get("/{id}", response_model=Company)
async def read_company(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get company by ID.
    """
    company = await crud_company.get(db, id=id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
