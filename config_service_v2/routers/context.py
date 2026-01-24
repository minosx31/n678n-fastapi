from fastapi import APIRouter, HTTPException, Depends
import httpx
from config_service_v2.core.config import SUPABASE_SECRET_KEY, SUPABASE_URL
from config_service_v2.db.context_repository import SupabaseContextRepository
from config_service_v2.models.models import Process
from config_service_v2.service import ContextService

context_router = APIRouter(prefix="/context")
context_service = ContextService(SupabaseContextRepository)
context_repository = SupabaseContextRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY,
    table_name="processes"
)

@context_router.post("/uploadcontext")
async def create_context(process: Process):
    result = await context_service.upload_context(process)
    return {"ok": True, "processId": process.processId}
