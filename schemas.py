from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class StatusEnum(str, Enum):
    open = "open"
    resolved = "resolved"


class ComplaintCreate(BaseModel):
    address: str = Field(..., min_length=5, max_length=500)
    category: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=10, max_length=2000)
    submitter_name: Optional[str] = "Anonymous"


class ComplaintResponse(BaseModel):
    id: int
    address: str
    lat: float
    lng: float
    category: str
    description: str
    submitter_name: str
    status: StatusEnum
    created_at: datetime

    class Config:
        from_attributes = True


class PinResponse(BaseModel):
    """Grouped complaints at a specific lat/lng — used for map pins."""
    lat: float
    lng: float
    address: str
    complaints: List[ComplaintResponse]
    all_resolved: bool  # True → green pin, False → red pin


class ResolveRequest(BaseModel):
    admin_token: str  # Simple token-based auth for resolving issues
