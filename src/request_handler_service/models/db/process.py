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

__all__ = ["Process"]