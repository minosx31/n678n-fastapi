import bson
from abc import ABC, abstractmethod
from pymongo import AsyncMongoClient
from config_service_v2.models.models import AppConfig, AppConfigUpdate

class ConfigRepository(ABC):
    @abstractmethod
    async def get_config(self, config_id: str) -> dict:
        pass

    @abstractmethod
    async def upload_config(self, config_data: AppConfig) -> dict:
        pass

    @abstractmethod
    async def delete_config(self, config_id: str) -> dict:
        pass

    @abstractmethod
    async def update_config(self, config_id: str, update_data: AppConfigUpdate) -> dict:
        pass

class MongoConfigRepository(ConfigRepository):
    def __init__(self, mongo_uri: str, db_name: str, collection_name: str):
        self.client = AsyncMongoClient(mongo_uri)
        self.db = self.client[db_name]  
        self.collection = self.db[collection_name] 

    async def disconnect(self):
        self.client.close()

    async def get_config(self, config_id: str) -> dict:
        config = await self.collection.find_one({"_id": bson.ObjectId(config_id)}) 
        if not config:
            raise Exception("Config not found")
        config["_id"] = str(config["_id"])  # Need to convert to string for json, fastapi don't know how to handle ObjectId from mongo
        return config

    async def upload_config(self, config_data: AppConfig) -> dict:
        result = await self.collection.insert_one(config_data.model_dump()) 
        return {"inserted_id": str(result.inserted_id)}

    async def delete_config(self, config_id: str) -> dict:
        result = await self.collection.delete_one({"_id": bson.ObjectId(config_id)})
        if result.deleted_count == 0:
            return {"deleted_count": "Config not found"}
        return {"deleted_count": result.deleted_count}

    async def update_config(self, config_id: str, update_data: AppConfigUpdate) -> dict:
        result = await self.collection.update_one(
            {"_id": bson.ObjectId(config_id)},
            {"$set": update_data.model_dump(exclude_unset=True)}
        )
        if result.modified_count == 0:
            return {"modified_count": "No changes were made"}

        return {"modified_count": result.modified_count}
