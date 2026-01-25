from abc import ABC, abstractmethod
from typing import Optional

from src.document_service.models.documents import DocumentPayload

class DocumentRepository(ABC):
    @abstractmethod
    async def get_document(self, document_url: str) -> DocumentPayload:
        pass
        
    @abstractmethod
    async def upload_document(self, file, filename: Optional[str] = None) -> str:
        pass

    @abstractmethod
    async def delete_document(self, document_url: str) -> None:
        pass
