from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class Process(BaseModel):
    process_id: str
    name: str
    description: str
    version: str
    created_by: str
    created_at: datetime

    policies: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    risk_definitions: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    reference_documents: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    form_definitions: Optional[List[Dict[str, Any]]] = Field(default_factory=list)



class AppConfig(BaseModel):
    name: str

    apiUrls: List[str] = Field(default_factory=list)

    contextDbUrl: Optional[str] = None
    configDbUrl: Optional[str] = None

    extras: Dict[str, Any] = Field(default_factory=dict)


class AppConfigUpdate(BaseModel):
    name: Optional[str] = None

    apiUrls: Optional[List[str]] = None

    contextDbUrl: Optional[str] = None
    configDbUrl: Optional[str] = None

    extras: Optional[Dict[str, Any]] = None


class ProcessWithConfig(BaseModel):
    process: Process
    config: AppConfig


__all__ = ["ProcessWithConfig", "Process", "AppConfig"]
