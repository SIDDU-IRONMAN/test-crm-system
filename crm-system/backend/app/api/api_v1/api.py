from fastapi import APIRouter
from app.api.api_v1.endpoints import login, companies, contacts, deals, activities, tasks, tickets, feedbacks, analytics, users, leads

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(companies.router, prefix="/companies", tags=["companies"])
api_router.include_router(contacts.router, prefix="/contacts", tags=["contacts"])
api_router.include_router(deals.router, prefix="/deals", tags=["deals"])
api_router.include_router(leads.router, prefix="/leads", tags=["leads"])
api_router.include_router(activities.router, prefix="/activities", tags=["activities"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
api_router.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
api_router.include_router(feedbacks.router, prefix="/feedbacks", tags=["feedbacks"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
