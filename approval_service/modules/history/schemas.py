from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AuditLog(BaseModel):
    """Schema for audit log entry"""
    id: str
    approval_id: str
    action: str
    performed_by: str
    timestamp: datetime
    details: Optional[dict] = None


class AuditLogResponse(BaseModel):
    """Schema for audit log response"""
    id: str
    approval_id: str
    action: str
    performed_by: str
    timestamp: datetime
    details: Optional[dict]
