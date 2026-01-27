
from realtime import List
from src.process_service.db.process_repository import ProcessRepository
from src.process_service.models.models import Process

class ProcessService:
    def __init__(self, process_repository: ProcessRepository):
        self.process_repository = process_repository

    async def upload_process(self, process_data: Process) -> dict:
        return await self.process_repository.upload_process(process_data)
    async def list_processes(self) -> List[Process]:
        return await self.process_repository.get_all_processes()
    async def get_single_process(self, process_id: str) -> Process:
        return await self.process_repository.get_process_by_id(process_id)

    async def delete_process(self, process_id: str) -> dict:
        print(f"Deleting process with ID: {process_id}")
        return await self.process_repository.delete_process(process_id)

