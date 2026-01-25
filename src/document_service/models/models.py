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

    formDefinition: Dict[str, Any]
    policies: List[Dict[str, Any]] = Field(default_factory=list)
    riskDefinitions: List[Dict[str, Any]] = Field(default_factory=list)
    referenceDocuments: List[Dict[str, Any]] = Field(default_factory=list)

    agentConfig: Dict[str, Any] = Field(default_factory=dict)
    audit: Dict[str, Any] = Field(default_factory=dict)


class AppConfig(BaseModel):
    name: str

    apiUrls: List[str] = Field(default_factory=list)

    contextDbUrl: Optional[str] = None
    configDbUrl: Optional[str] = None

    extras: Dict[str, Any] = Field(default_factory=dict)


class ProcessWithConfig(BaseModel):
    process: Process
    config: AppConfig


__all__ = ["ProcessWithConfig", "Process", "AppConfig"]
