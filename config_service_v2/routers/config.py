from fastapi import APIRouter, HTTPException
import httpx
from config_service_v2.core.config import MONGO_URI
from config_service_v2.db.config_repository import MongoConfigRepository
from config_service_v2.models.models import AppConfigUpdate
from config_service_v2.service import ConfigServiceV2
from document_service.models.models import AppConfig

config_router = APIRouter()
config_repository = MongoConfigRepository(mongo_uri=MONGO_URI, db_name="config_db", collection_name="configs")
config_service = ConfigServiceV2(config_repository)

@config_router.post("/uploadconfig")
async def upload_config(config_data: AppConfig):
    return await config_service.upload_config(config_data)

@config_router.get("/getconfig/{config_id}")
async def get_config(config_id: str):
    return await config_service.get_config(config_id)

@config_router.delete("/deleteconfig/{config_id}")
async def delete_config(config_id: str):
    return await config_service.delete_config(config_id)

@config_router.put("/updateconfig/{config_id}")
async def update_config(config_id: str, update_data: AppConfigUpdate):
    return await config_service.update_config(config_id, update_data)