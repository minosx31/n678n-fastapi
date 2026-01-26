import uuid
from typing import Optional
from supabase import acreate_client, AsyncClient

from ..models.db.request import RequestRecord
from ..models.dtos.submit_approval_request import SubmitApprovalRequest
from ..repo.request_repo_interface import RequestRepository

class SupabaseRequestRepository(RequestRepository):
	def __init__(self, supabase_url: str, supabase_key: str, table: str = "n678n_request"):
		self.supabase_url = supabase_url
		self.supabase_key = supabase_key
		self.table = table
		self._client: Optional[AsyncClient] = None

	async def _get_client(self) -> AsyncClient:
		if self._client is None:
			self._client = await acreate_client(self.supabase_url, self.supabase_key)
		return self._client

	async def insert_request(self, request: SubmitApprovalRequest) -> RequestRecord:
		client = await self._get_client()
		record = RequestRecord(
			externalRequestId=request.requestContext.requestId,
			internalRequestId=str(uuid.uuid4()),
			webhookUrl=request.requestContext.webhookUrl,
			submittedBy=request.requestContext.submittedBy,
			submittedAt=request.requestContext.submittedAt,
		)
		payload = record.model_dump(by_alias=True)
		response = await client.table(self.table).insert(payload).execute()
		if not response.data:
			raise ValueError("Failed to insert request record")
		return RequestRecord.model_validate(response.data[0])

__all__ = ["SupabaseRequestRepository"]
