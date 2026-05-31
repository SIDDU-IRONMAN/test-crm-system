import asyncio
from sqlalchemy.future import select
from app.db.session import AsyncSessionLocal
from app.crud.crud_user import user as crud_user
from app.crud.crud_lead import lead as crud_lead
from app.schemas.user import UserCreate
from app.schemas.lead import LeadCreate
from app.models.lead import Lead, LeadStatus
# Import all other models to populate SQLAlchemy metadata registry
from app.models.user import User
from app.models.company import Company
from app.models.contact import Contact
from app.models.deal import Deal
from app.models.activity import Activity
from app.models.task import Task
from app.models.ticket import Ticket
from app.models.feedback import Feedback

async def seed():
    async with AsyncSessionLocal() as db:
        user = await crud_user.get_by_email(db, email="admin@example.com")
        if not user:
            print("Creating admin user...")
            user = await crud_user.create(
                db,
                obj_in=UserCreate(
                    email="admin@example.com",
                    password="password123",
                    full_name="Admin User",
                    role="admin"
                )
            )
            print("Admin user created successfully!")
        else:
            print("Admin user already exists.")

        # Seed some dummy leads
        leads_to_create = [
            LeadCreate(
                first_name="John",
                last_name="Doe",
                email="john.doe@acme.com",
                phone="+1-555-0199",
                company_name="Acme Corp",
                status=LeadStatus.NEW,
                source="Website",
                notes="Interested in enterprise cloud migration pricing.",
                owner_id=user.id
            ),
            LeadCreate(
                first_name="Jane",
                last_name="Smith",
                email="jane.smith@globex.org",
                phone="+1-555-0145",
                company_name="Globex Corporation",
                status=LeadStatus.CONTACTED,
                source="Referral",
                notes="Referred by partner. Wants a demo of the analytics dash.",
                owner_id=user.id
            ),
            LeadCreate(
                first_name="Alice",
                last_name="Johnson",
                email="alice.j@initech.net",
                phone="+1-555-0182",
                company_name="Initech LLC",
                status=LeadStatus.NEW,
                source="Cold Call",
                notes="Left a voicemail. Follow up next Monday.",
                owner_id=user.id
            )
        ]

        for lead_in in leads_to_create:
            res = await db.execute(select(Lead).filter(Lead.email == lead_in.email))
            if not res.scalars().first():
                print(f"Creating lead: {lead_in.first_name} {lead_in.last_name}")
                await crud_lead.create(db, obj_in=lead_in)
            else:
                print(f"Lead {lead_in.email} already exists.")

if __name__ == "__main__":
    asyncio.run(seed())
