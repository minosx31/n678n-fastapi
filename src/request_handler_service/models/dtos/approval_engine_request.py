from typing import Any, Dict, List
from pydantic import BaseModel, Field

class RequestContext(BaseModel):
	requestId: str
	processId: str
	submittedBy: str
	submittedAt: str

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

class ApprovalEngineRequest(BaseModel):
	requestContext: RequestContext
	formData: Dict[str, Any]	
	policies: List[Dict[str, Any]] = Field(default_factory=list)
	riskDefinitions: List[Dict[str, Any]] = Field(default_factory=list)
	referenceDocuments: List[Dict[str, Any]] = Field(default_factory=list)
	formDefinitions: List[Dict[str, Any]] = Field(default_factory=list)

__all__ = [
	"ApprovalEngineRequest",
	"RequestContext",
	"Policy",
	"RiskThresholds",
	"RiskDefinition",
	"ReferenceDocument",
]
