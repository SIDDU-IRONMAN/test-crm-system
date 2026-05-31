from typing import Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.base import CRUDBase
from app.models.lead import Lead, LeadStatus
from app.schemas.lead import LeadCreate, LeadUpdate, LeadConvert
from app.models.company import Company
from app.models.contact import Contact
from app.models.deal import Deal, DealStage

class CRUDLead(CRUDBase[Lead, LeadCreate, LeadUpdate]):
    async def convert_lead(
        self, db: AsyncSession, *, db_obj: Lead, convert_in: LeadConvert
    ) -> Lead:
        # 1. Create or Find Company (if company_name is set)
        company_id = None
        if db_obj.company_name:
            # Check if company already exists
            company_result = await db.execute(
                select(Company).filter(Company.name == db_obj.company_name)
            )
            company = company_result.scalars().first()
            if not company:
                company = Company(
                    name=db_obj.company_name,
                    industry="Unknown",
                    website=""
                )
                db.add(company)
                await db.flush() # Populate ID
            company_id = company.id

        # 2. Create Contact
        # Check if contact already exists with this email
        contact_result = await db.execute(
            select(Contact).filter(Contact.email == db_obj.email)
        )
        contact = contact_result.scalars().first()
        if not contact:
            contact = Contact(
                first_name=db_obj.first_name,
                last_name=db_obj.last_name,
                email=db_obj.email,
                phone=db_obj.phone,
                company_id=company_id,
                owner_id=db_obj.owner_id
            )
            db.add(contact)
            await db.flush() # Populate ID

        # 3. Create Deal if requested
        if convert_in.create_deal:
            deal_title = f"{db_obj.company_name or f'{db_obj.first_name} {db_obj.last_name}'} Deal"
            deal = Deal(
                title=deal_title,
                amount=convert_in.deal_amount,
                stage=DealStage.LEAD,
                company_id=company_id,
                contact_id=contact.id,
                owner_id=db_obj.owner_id
            )
            db.add(deal)

        # 4. Mark Lead as Qualified
        db_obj.status = LeadStatus.QUALIFIED
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

lead = CRUDLead(Lead)
