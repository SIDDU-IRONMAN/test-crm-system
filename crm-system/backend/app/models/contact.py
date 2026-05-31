import uuid
from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db.session import Base

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name = Column(String, index=True, nullable=False)
    last_name = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String)
    
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"))
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

    company = relationship("Company", back_populates="contacts")
    owner = relationship("User") # Owners are users
    deals = relationship("Deal", back_populates="contact")
    activities = relationship("Activity", back_populates="contact", cascade="all, delete-orphan")
