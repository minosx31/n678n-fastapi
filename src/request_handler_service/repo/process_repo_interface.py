from abc import ABC, abstractmethod

from ..models.db.process import Process

class ProcessRepository(ABC):
    @abstractmethod
    async def get_process_by_id(self, process_id: str) -> Process:
        pass
