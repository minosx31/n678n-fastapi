from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

class ExternalRequestContext(BaseModel):
	requestId: str
	processId: str
	webhookUrl: str
	submittedBy: str
	submittedAt: str

class InternalRequestContext(BaseModel):
	requestId: str
	processId: str
	webhookUrl: str
	submittedBy: str
	submittedAt: str

class SubmittedApprovalRequest(BaseModel):
	requestContext: ExternalRequestContext
	formData: Dict[str, Any]

class EnrichedApprovalRequest(BaseModel):
	requestContext: InternalRequestContext
	formData: Dict[str, Any]
	policies: List[Dict[str, Any]] = Field(default_factory=list)
	riskDefinitions: List[Dict[str, Any]] = Field(default_factory=list)
	referenceDocuments: List[Dict[str, Any]] = Field(default_factory=list)
	formDefinitions: List[Dict[str, Any]] = Field(default_factory=list)
	enrichedAt: Optional[datetime] = None

class ProcessDomain(BaseModel):
	process_id: str
	name: str
	description: str
	version: str
	created_by: str
	created_at: datetime
	policies: List[Dict[str, Any]] = Field(default_factory=list)
	risk_definitions: List[Dict[str, Any]] = Field(default_factory=list)
	reference_documents: List[Dict[str, Any]] = Field(default_factory=list)
	form_definitions: List[Dict[str, Any]] = Field(default_factory=list)

__all__ = [
	"ExternalRequestContext",
	"InternalRequestContext",
	"SubmittedApprovalRequest",
	"EnrichedApprovalRequest",
	"ProcessDomain",
]
