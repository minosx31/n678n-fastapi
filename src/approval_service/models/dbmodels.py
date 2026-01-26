from typing import List, Dict, Any
from pydantic import BaseModel, Field, model_validator
from datetime import datetime
import uuid

from approval_service.models.apimodels import ExecutionPayload

class AuditRecord(BaseModel):
    request_id: str
    process_id: str
    steps_taken: List[Dict[str, Any]] 
    created_at: str = datetime.now().isoformat() 
    @staticmethod
    def from_execution_payload(data: ExecutionPayload) -> 'AuditRecord':
        return AuditRecord(
            request_id=data.requestContext.requestId,
            process_id=data.requestContext.processId,
            steps_taken=[
                step.model_dump()
                for step in data.stepsTaken
            ],
            created_at=datetime.now().isoformat() 
        )
      
class N678nRequest(BaseModel):
    internal_request_id: uuid.UUID
    external_request_id: str | None = None
    webhook_url: str
    submitted_by: str
    submitted_at: str
    created_at: str = datetime.now().isoformat() 

class RequestRecord(BaseModel):
	externalRequestId: str = Field(alias="external_request_id")
	internalRequestId: str = Field(alias="internal_request_id")
	webhookUrl: str = Field(alias="webhook_url")
	submittedBy: str = Field(alias="submitted_by")
	submittedAt: datetime = Field(alias="submitted_at")
	model_config = {"populate_by_name": True}