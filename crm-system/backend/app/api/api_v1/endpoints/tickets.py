from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.crud.crud_ticket import ticket as crud_ticket
from app.schemas.ticket import Ticket, TicketCreate, TicketUpdate

router = APIRouter()

@router.get("/", response_model=List[Ticket])
async def read_tickets(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    tickets = await crud_ticket.get_multi(db, skip=skip, limit=limit)
    return tickets

@router.post("/", response_model=Ticket)
async def create_ticket(
    *,
    db: AsyncSession = Depends(deps.get_db),
    ticket_in: TicketCreate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    ticket = await crud_ticket.create(db, obj_in=ticket_in)
    return ticket

@router.put("/{id}", response_model=Ticket)
async def update_ticket(
    *,
    db: AsyncSession = Depends(deps.get_db),
    id: str,
    ticket_in: TicketUpdate,
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    ticket = await crud_ticket.get(db, id=id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket = await crud_ticket.update(db, db_obj=ticket, obj_in=ticket_in)
    return ticket
