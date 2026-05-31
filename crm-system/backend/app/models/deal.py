import uuid
import enum
from sqlalchemy import Column, String, ForeignKey, Numeric, Enum, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.session import Base

class DealStage(str, enum.Enum):
    LEAD = "Lead"
    CONTACTED = "Contacted"
    PROPOSAL = "Proposal"
    NEGOTIATION = "Negotiation"
    WON = "Won"
    LOST = "Lost"

class Deal(Base):
    __tablename__ = "deals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, index=True, nullable=False)
    amount = Column(Numeric(precision=10, scale=2), default=0.00)
    stage = Column(Enum(DealStage), default=DealStage.LEAD)
    expected_close_date = Column(Date)

    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"))
    contact_id = Column(UUID(as_uuid=True), ForeignKey("contacts.id"))
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

    company = relationship("Company", back_populates="deals")
    contact = relationship("Contact", back_populates="deals")
    owner = relationship("User")
    activities = relationship("Activity", back_populates="deal", cascade="all, delete-orphan")
