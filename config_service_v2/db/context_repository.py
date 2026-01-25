import uuid
from abc import ABC, abstractmethod
from typing import Optional
from supabase import acreate_client, AsyncClient
from config_service_v2.models.models import Process


class ContextRepository(ABC):
    @abstractmethod
    async def upload_context(self, context_data: Process) -> dict:
        pass


class SupabaseContextRepository(ContextRepository):
    def __init__(self, supabase_url: str, supabase_key: str, table_name: str):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self.table_name = table_name  # e.g., "contexts"
        self.client: Optional[AsyncClient] = None

    async def initialize(self):
        """Call this before using the repo"""
        self.client = await acreate_client(self.supabase_url, self.supabase_key)

    async def close(self):
        if self.client:
            await self.client.close()

    async def upload_context(self, context_data: Process) -> dict:
        if not self.client:
            raise Exception("Client not initialized. Call initialize() first.")
        
        data_dict = context_data.model_dump()
        
        response = await self.client.table(self.table_name).insert(data_dict).execute()
        return {"inserted_id": response.data[0]["id"] if response.data else None}
