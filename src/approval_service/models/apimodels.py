from pydantic import BaseModel


from typing import Any, Dict, List
from pydantic import BaseModel

class WebhookPayload(BaseModel):
    decision: Dict[str, Any]  
    auditUrl: str
    externalRequestId: str


class RequestContext(BaseModel):
    requestId: str
    processId: str


class Decision(BaseModel):
    code: str
    meaning: str
    confidence: float


class DecisionPayload(BaseModel):
    requestContext: RequestContext
    decision: Decision
    reasoning: Dict[str, Any]
    evidence: Dict[str, Any]


class StepTaken(BaseModel):
    stepNumber: int
    agentMetadata: Dict[str, Any]  # <- Simple dict, no nested model
    description: str
    timestamp: str
    status: str
    input: Dict[str, Any]
    output: Dict[str, Any]


class ExecutionPayload(BaseModel):
    requestContext: RequestContext
    stepsTaken: List[StepTaken]


class N8nApprovalResult(BaseModel):
    decisionPayload: DecisionPayload
    executionPayload: ExecutionPayload
