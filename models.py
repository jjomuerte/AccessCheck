from sqlalchemy import Column, Integer, String, Float, Text, DateTime, Enum
from sqlalchemy.sql import func
import enum
from database import Base


class StatusEnum(str, enum.Enum):
    open = "open"
    resolved = "resolved"


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String(500), nullable=False)
    lat = Column(Float, nullable=False)
    lng = Column(Float, nullable=False)
    category = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    submitter_name = Column(String(200), default="Anonymous")
    status = Column(Enum(StatusEnum), default=StatusEnum.open, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
