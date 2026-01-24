from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class Process(BaseModel):
    processId: str
    name: str
    description: str
    version: str
    createdBy: str
    createdAt: datetime

    # Optional fields with defaults
    formDefinition: Optional[Dict[str, Any]] = Field(default_factory=dict)
    policies: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    riskDefinitions: Optional[List[Dict[str, Any]]] = Field(default_factory=list)
    referenceDocuments: Optional[List[Dict[str, Any]]] = Field(default_factory=list)

    agentConfig: Optional[Dict[str, Any]] = Field(default_factory=dict)
    audit: Optional[Dict[str, Any]] = Field(default_factory=dict)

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
