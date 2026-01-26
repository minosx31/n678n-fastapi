from datetime import datetime
from pydantic import BaseModel, Field

class RequestRecord(BaseModel):
	externalRequestId: str = Field(alias="external_request_id")
	internalRequestId: str = Field(alias="internal_request_id")
	webhookUrl: str = Field(alias="webhook_url")
	submittedBy: str = Field(alias="submitted_by")
	submittedAt: datetime = Field(alias="submitted_at")
	
	model_config = {"populate_by_name": True}

__all__ = ["RequestRecord"]
