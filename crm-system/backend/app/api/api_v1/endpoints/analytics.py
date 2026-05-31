from typing import Any, Dict, List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func
from sqlalchemy.future import select
from app.api import deps
from app.models.deal import Deal, DealStage
from app.models.ticket import Ticket, TicketStatus
from app.models.contact import Contact

router = APIRouter()

@router.get("/dashboard")
async def get_dashboard_analytics(
    db: AsyncSession = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_active_user),
) -> Any:
    # 1. Deals by Stage
    deals_by_stage_query = await db.execute(
        select(Deal.stage, func.count(Deal.id)).group_by(Deal.stage)
    )
    deals_by_stage = [
        {"name": row[0], "value": row[1]} for row in deals_by_stage_query.all()
    ]

    # 2. Tickets by Status
    tickets_by_status_query = await db.execute(
        select(Ticket.status, func.count(Ticket.id)).group_by(Ticket.status)
    )
    tickets_by_status = [
        {"name": row[0], "value": row[1]} for row in tickets_by_status_query.all()
    ]

    # 3. Basic Stats
    total_contacts = await db.execute(select(func.count(Contact.id)))
    total_deals = await db.execute(select(func.count(Deal.id)))
    total_revenue = await db.execute(select(func.sum(Deal.amount)).filter(Deal.stage == DealStage.WON))
    
    return {
        "deals_by_stage": deals_by_stage,
        "tickets_by_status": tickets_by_status,
        "summary": {
            "total_contacts": total_contacts.scalar() or 0,
            "total_deals": total_deals.scalar() or 0,
            "won_revenue": float(total_revenue.scalar() or 0),
        }
    }
