
from multiprocessing import Process
from config_service_v2.db.config_repository import ConfigRepository
from config_service_v2.db.context_repository import ContextRepository
from document_service.models.models import AppConfig


class ConfigServiceV2:
    def __init__(self, config_repository: ConfigRepository):
        self.config_repository = config_repository

    def get_config(self, config_id: str):
        return self.config_repository.get_config(config_id)

    def upload_config(self, config_dto: AppConfig):
        return self.config_repository.upload_config(config_dto)
    
    def delete_config(self, config_id: str):
        return self.config_repository.delete_config(config_id)
    
    def update_config(self, config_id: str, update_data):
        return self.config_repository.update_config(config_id, update_data)

class ContextService:
    def __init__(self, context_repository: ContextRepository):
        self.context_repository = context_repository

    def upload_context(self, process: Process):
        return self.context_repository.upload_context(process)
