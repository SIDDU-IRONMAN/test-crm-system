import uuid
import enum
from datetime import datetime, timezone
from sqlalchemy import Column, String, ForeignKey, Enum, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.session import Base

class ActivityType(str, enum.Enum):
    NOTE = "Note"
    CALL = "Call"
    EMAIL = "Email"
    MEETING = "Meeting"

class Activity(Base):
    __tablename__ = "activities"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    type = Column(Enum(ActivityType), default=ActivityType.NOTE)
    description = Column(Text)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    contact_id = Column(UUID(as_uuid=True), ForeignKey("contacts.id"), nullable=False)
    deal_id = Column(UUID(as_uuid=True), ForeignKey("deals.id"), nullable=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    contact = relationship("Contact", back_populates="activities")
    deal = relationship("Deal", back_populates="activities")
    user = relationship("User") # User who created the activity
