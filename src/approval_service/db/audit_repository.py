
from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from supabase import acreate_client, AsyncClient
from approval_service.models.apimodels import ExecutionPayload
from approval_service.models.dbmodels import AuditRecord


class AuditRepository(ABC):
    @abstractmethod
    async def upload_audit_log(self, audit_data: AuditRecord) -> dict:
        pass

    @abstractmethod
    async def get_audit_log_by_id(self, audit_id: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    async def get_all_audit_logs(self) -> List[Dict[str, Any]]:
        pass

class SupabaseAuditRepository(AuditRepository):
    def __init__(self, supabase_url: str, supabase_key: str, main_table: str = "audit_logs_fast_api"):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self._client: Optional[AsyncClient] = None

    async def _get_client(self) -> AsyncClient:
        if self._client is None:
            self._client = await acreate_client(self.supabase_url, self.supabase_key)
        return self._client

    async def upload_audit_log(self, audit_data: ExecutionPayload) -> dict:
        """Insert an audit log into the audit_logs table."""
        client = await self._get_client()
        response = await client.table("audit_logs_fast_api").insert(audit_data.model_dump()).execute()
        return response.data[0]
    
    async def get_audit_log_by_id(self, audit_id: str) -> Dict[str, Any]:
        """Retrieve an audit log by its ID."""
        client = await self._get_client()
        response = await client.table("audit_logs_fast_api").select("*").eq("audit_id", audit_id).execute()
        if response.data:
            return response.data[0]
        else:
            raise ValueError(f"Audit log with ID {audit_id} not found.")
    async def get_all_audit_logs(self) -> List[Dict[str, Any]]:
        """Retrieve all audit logs."""
        client = await self._get_client()
        response = await client.table("audit_logs_fast_api").select("*").execute()
        return response.data