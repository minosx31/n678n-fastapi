from pydantic import BaseModel
from typing import Any, Dict, List

# Nested Models
class RequestContext(BaseModel):
    requestId: str
    processId: str

class Decision(BaseModel):
    code: str
    meaning: str
    confidence: float

class Reasoning(BaseModel):
    detailedReasons: List[str]
    summary: str

class Evidence(BaseModel):
    referenceDocuments: List[str]
    supportingDocuments: List[str]

class DecisionPayload(BaseModel):
    requestContext: RequestContext
    decision: Decision
    reasoning: Reasoning
    evidence: Evidence

class StepTaken(BaseModel):
    stepNumber: int
    agentNames: List[str]
    description: str
    timestamp: str
    status: str
    input: Any
    output: Any

class ExecutionPayload(BaseModel):
    requestContext: RequestContext
    stepsTaken: List[StepTaken]

# DTO OUT
class WebhookPayload(BaseModel):
    decisionPayload: Dict[str, Any]
    auditUrl: str
    requestId: str

# DTO IN
class N8nApprovalResult(BaseModel):
    decisionPayload: DecisionPayload
    executionPayload: ExecutionPayload
