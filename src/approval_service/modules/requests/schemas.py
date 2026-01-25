from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ApprovalRequest(BaseModel):
    """Schema for creating an approval request"""
    requester: str
    description: str
    amount: Optional[float] = None
    priority: str = "medium"


class ApprovalResponse(BaseModel):
    """Schema for approval request response"""
    id: str
    requester: str
    description: str
    amount: Optional[float]
    priority: str
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None


class ApprovalUpdate(BaseModel):
    """Schema for updating an approval request"""
    description: Optional[str] = None
    amount: Optional[float] = None
    priority: Optional[str] = None
