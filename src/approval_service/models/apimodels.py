from pydantic import BaseModel


from typing import Any, Dict, List
from pydantic import BaseModel

class WebhookPayload(BaseModel):
    decisionPayload: Dict[str, Any]  
    auditUrl: str
    requestId: str


class RequestContext(BaseModel):
    requestId: str
    processId: str


class Decision(BaseModel):
    code: str
    meaning: str
    confidence: float

class Reasons(BaseModel):
    detailedReasons: List[str]
    summary: str

class Documents(BaseModel):
    referenceDocuments: List[str]
    supportingDocuments: List[str]


class DecisionPayload(BaseModel):
    requestContext: RequestContext
    decision: Decision
    reasoning: Reasons
    evidence: Documents


class StepTaken(BaseModel):
    stepNumber: int
    agentName: str
    description: str
    timestamp: str
    status: str
    input: Any
    output: Any


class ExecutionPayload(BaseModel):
    requestContext: RequestContext
    stepsTaken: List[StepTaken]


class N8nApprovalResult(BaseModel):
    decisionPayload: DecisionPayload
    executionPayload: ExecutionPayload
