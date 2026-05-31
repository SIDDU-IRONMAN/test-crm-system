from typing import List
from sqlalchemy.future import select
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.base import CRUDBase
from app.models.contact import Contact
from app.schemas.contact import ContactCreate, ContactUpdate

class CRUDContact(CRUDBase[Contact, ContactCreate, ContactUpdate]):
    async def get_multi(
        self, db: AsyncSession, *, skip: int = 0, limit: int = 100
    ) -> List[Contact]:
        result = await db.execute(
            select(self.model)
            .options(joinedload(self.model.company))
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()

contact = CRUDContact(Contact)
