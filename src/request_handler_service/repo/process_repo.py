from typing import Optional
import uuid
from supabase import acreate_client, AsyncClient

from ..models.db.process import Process
from ..repo.process_repo_interface import ProcessRepository

class SupabaseProcessRepository(ProcessRepository):
    def __init__(self, supabase_url: str, supabase_key: str, main_table: str = "processes"):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self.main_table = main_table  # "processes"
        self.policy_table = "policies"  # child table
        self.risk_table = "risk_definitions"  # child table
        self.doc_table = "reference_documents"  # child table
        self.form_def_table = "form_definitions"  # child table
        self._client: Optional[AsyncClient] = None

    async def _get_client(self) -> AsyncClient:
        if self._client is None:
            self._client = await acreate_client(self.supabase_url, self.supabase_key)
        return self._client

    async def get_process_by_id(self, process_id: str) -> Process:
        """Fetch single process and map to Process model."""
        client = await self._get_client()
        
        cleaned_process_id = process_id.strip()
        uuid.UUID(cleaned_process_id)  # Validate

        response = await client.table(self.main_table).select(f"""
            *,
            {self.policy_table}(*),
            {self.risk_table}(*),
            {self.doc_table}(*),
            {self.form_def_table}(*)
        """).eq("process_id", cleaned_process_id).execute()
        
        if not response.data:
            raise ValueError(f"Process {process_id} not found")
        
        # Map directly to your Process model
        return Process.model_validate(response.data[0])
