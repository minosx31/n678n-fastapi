from datetime import datetime
from typing import Any, Dict

from pydantic import BaseModel

class RequestContext(BaseModel):
	requestId: str
	processId: str
	webhookUrl: str
	submittedBy: str
	submittedAt: datetime

class SubmitApprovalRequest(BaseModel):
	requestContext: RequestContext
	formData: Dict[str, Any]

__all__ = ["SubmitApprovalRequest", "RequestContext"]
