import logging
from click import UUID
from fastapi import APIRouter, HTTPException, Depends
import httpx
from postgrest import APIError
from process_service.core.config import SUPABASE_SECRET_KEY, SUPABASE_URL
from process_service.db.process_repository import SupabaseProcessRepository
from process_service.models.models import Process
from process_service.service import  ProcessService
logger = logging.getLogger(__name__)

process_router = APIRouter()
process_repository = SupabaseProcessRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY,
)

process_service = ProcessService(process_repository)

@process_router.post("/upload", response_model=dict)
async def create_process(process: Process):
    result = await process_service.upload_process(process)
    return {"ok": True, "processId": process.process_id}

@process_router.get("/all", response_model=list)
async def list_processes():
    processes = await process_service.list_processes()
    return processes

@process_router.get("/get/{process_id}", response_model=Process)
async def get_process(process_id: str):
    process = await process_service.get_single_process(process_id)
    return process

@process_router.delete("/delete/{process_id}", response_model=dict)
async def delete_process(process_id: str):
    logger.info(f"Received request to delete process with ID: {process_id}")
    print(f"Received request to delete process with ID: {process_id}")
    result = await process_service.delete_process(process_id)
    return result