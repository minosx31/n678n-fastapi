from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid
from supabase import acreate_client, AsyncClient
from ..models.models import Process


class ProcessRepository(ABC):
    @abstractmethod
    async def upload_process(self, process_data: Process) -> dict:
        pass

    @abstractmethod
    async def get_all_processes(self) -> list[Process]:
        pass

    @abstractmethod
    async def get_process_by_id(self, process_id: str) -> Process:
        pass
    @abstractmethod
    async def delete_process(self, process_id: str) -> dict:
        pass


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

    async def upload_process(self, process_data: Process) -> dict:  
        """Insert a process and its related entities into tables."""
        client = await self._get_client()

        # 1. Insert into main "processes" table
        main_data = {
            "process_id": process_data.process_id,
            "name": process_data.name,
            "description": process_data.description,
            "version": process_data.version,
            "created_by": process_data.created_by,
            "created_at": process_data.created_at.isoformat() if process_data.created_at else datetime.now().isoformat(),
        }

        main_resp = await client.table(self.main_table).insert(main_data).execute()
        process_id = main_resp.data[0]["process_id"]

        # 2. Insert related policies
        if process_data.policies:
            await client.table(self.policy_table).insert([
                {
                    "process_id": process_id,
                    "policy_id": str(uuid.uuid4()),
                    "policy_text": p.get("policy_text"),
                    "severity": p.get("severity"),
                    "type": p.get("type"),
                    "version": p.get("version"),
                    "created_at": datetime.now().isoformat(),
                } for p in process_data.policies
            ]).execute()

        # 3. Insert related risk definitions
        if process_data.risk_definitions:
            await client.table(self.risk_table).insert([
                {
                    "process_id": process_id,
                    "risk_id": str(uuid.uuid4()),
                    "risk_definition": r.get("risk_definition"),
                    "thresholds": r.get("thresholds"),
                    "version": r.get("version"),
                    "created_at": datetime.now().isoformat(),
                } for r in process_data.risk_definitions
            ]).execute()

        # 4. Insert related reference documents
        if process_data.reference_documents:
            await client.table(self.doc_table).insert([
                {
                    "process_id": process_id,
                    "document_id": str(uuid.uuid4()),
                    "name": d.get("name"),
                    "type": d.get("type"),
                    "version": d.get("version"),
                    "access_url": d.get("access_url"),
                    "created_at": datetime.now().isoformat(),
                } for d in process_data.reference_documents
            ]).execute()
        # 5. Insert related form definitions - New table 
        if process_data.form_definitions:
            await client.table(self.form_def_table).insert([
                {
                    "process_id": process_id,
                    "form_definition_id": str(uuid.uuid4()),
                    "title": f.get("title"),
                    "description": f.get("description"),
                    "fields": f.get("fields"),
                    "version": f.get("version"),
                    "created_at": datetime.now().isoformat(),
                } for f in process_data.form_definitions
            ]).execute()

        return {"process_id": process_id, "action": "inserted"}
    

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
    async def get_all_processes(self) -> list[Process]:
        """Fetch all processes with their related data."""
        client = await self._get_client()
        response = await client.table(self.main_table).select(f"""
            *,
            {self.policy_table}(*),
            {self.risk_table}(*),
            {self.doc_table}(*)
            {self.form_def_table}(*)
        """).order("created_at", desc=True).execute()

        # Map each row to Process model
        processes = []
        for row in response.data or []:
            processes.append(Process.model_validate(row))
        return processes

    async def delete_process(self, process_id: str) -> dict:
        """Delete a process and its related records."""
        client = await self._get_client()

        cleaned_process_id = process_id.strip()
        cleaned_process_id = uuid.UUID(cleaned_process_id)

        # Delete children first
        await client.table(self.policy_table).delete().eq("process_id", cleaned_process_id).execute()
        await client.table(self.risk_table).delete().eq("process_id", cleaned_process_id).execute()
        await client.table(self.doc_table).delete().eq("process_id", cleaned_process_id).execute()
        await client.table(self.form_def_table).delete().eq("process_id", cleaned_process_id).execute()
        # Delete main record
        response = await client.table(self.main_table).delete().eq("process_id", cleaned_process_id).execute()
        return {
            "deleted_count": len(response.data) if response.data else 0,
            "process_id": process_id,
            "status": "success" if response.data else "not_found",
        }
