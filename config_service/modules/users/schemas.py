from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime


class UserCreate(BaseModel):
    """Schema for creating a user"""
    username: str
    email: EmailStr
    full_name: str
    role: str
    department: Optional[str] = None


class UserResponse(BaseModel):
    """Schema for user response"""
    id: str
    username: str
    email: EmailStr
    full_name: str
    role: str
    department: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None


class UserUpdate(BaseModel):
    """Schema for updating a user"""
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[str] = None
    department: Optional[str] = None
    is_active: Optional[bool] = None


class RolePermissions(BaseModel):
    """Schema for role permissions"""
    role: str
    permissions: List[str]
    description: Optional[str] = None
