from abc import ABC, abstractmethod
from typing import Optional

from supabase import AsyncClient, acreate_client

from approval_service.models.dbmodels import RequestRecord
from approval_service.models.dbmodels import RequestRecord


class RequestRepository(ABC):
	@abstractmethod
	async def get_request(self, internal_request_id: str) -> RequestRecord:
		pass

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

	async def get_request(self, internal_request_id: str) -> RequestRecord:
		client = await self._get_client()
		response = await client.table(self.table).select("*").eq("internal_request_id", internal_request_id).execute()
		if response.data:
			return response.data[0]
		else:
			raise ValueError(f"Request with ID {internal_request_id} not found.")