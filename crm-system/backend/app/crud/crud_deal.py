from app.crud.base import CRUDBase
from app.models.deal import Deal
from app.schemas.deal import DealCreate, DealUpdate

class CRUDDeal(CRUDBase[Deal, DealCreate, DealUpdate]):
    pass

deal = CRUDDeal(Deal)
