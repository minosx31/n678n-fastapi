from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class WorkflowStep(BaseModel):
    """Schema for a workflow step"""
    step_number: int
    name: str
    approver_role: str
    required: bool = True
    timeout_hours: Optional[int] = None


class WorkflowCreate(BaseModel):
    """Schema for creating a workflow"""
    name: str
    description: Optional[str] = None
    steps: List[WorkflowStep]
    is_active: bool = True


class WorkflowResponse(BaseModel):
    """Schema for workflow response"""
    id: str
    name: str
    description: Optional[str]
    steps: List[WorkflowStep]
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None


class WorkflowUpdate(BaseModel):
    """Schema for updating a workflow"""
    name: Optional[str] = None
    description: Optional[str] = None
    steps: Optional[List[WorkflowStep]] = None
    is_active: Optional[bool] = None
