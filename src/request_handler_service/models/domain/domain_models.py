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

class Policy(BaseModel):
	policyId: str
	policyText: str
	type: str
	severity: str

class RiskThresholds(BaseModel):
	low: float
	medium: float
	high: float

class RiskDefinition(BaseModel):
	riskId: str
	riskDefinition: str
	thresholds: RiskThresholds
	description: str

class ReferenceDocument(BaseModel):
	documentId: str
	name: str
	type: str
	version: str
	accessUrl: str

class EnrichedApprovalRequest(BaseModel):
	requestContext: InternalRequestContext
	formData: Dict[str, Any]
	policies: List[Policy] = Field(default_factory=list)
	riskDefinitions: List[RiskDefinition] = Field(default_factory=list)
	referenceDocuments: List[ReferenceDocument] = Field(default_factory=list)
	enrichedAt: Optional[datetime] = None

class ProcessDomain(BaseModel):
	process_id: str
	name: str
	description: str
	version: str
	created_by: str
	created_at: datetime
	policies: List[Policy] = Field(default_factory=list)
	risk_definitions: List[RiskDefinition] = Field(default_factory=list)
	reference_documents: List[ReferenceDocument] = Field(default_factory=list)

__all__ = [
	"ExternalRequestContext",
	"InternalRequestContext",
	"SubmittedApprovalRequest",
	"Policy",
	"RiskThresholds",
	"RiskDefinition",
	"ReferenceDocument",
	"EnrichedApprovalRequest",
	"ProcessDomain",
]
