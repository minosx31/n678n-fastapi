from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TimestampModel(BaseModel):
    """Base model with timestamp fields"""
    created_at: datetime
    updated_at: Optional[datetime] = None


class ResponseModel(BaseModel):
    """Standard response model"""
    success: bool
    message: str
    data: Optional[dict] = None
