from fastapi import UploadFile
from typing import Optional

from src.document_service.repo.document_repo_interface import DocumentRepository
from src.document_service.models.documents import DocumentPayload, DocumentResponse

class DocumentService:
    def __init__(self, repository: DocumentRepository):
        self.repository = repository
    
    async def upload_document(self, file: UploadFile, filename: Optional[str] = None) -> DocumentResponse:
        document_url = await self.repository.upload_document(file, filename)
        return DocumentResponse(document_url=str(document_url))

    async def get_document(self, document_url: str) -> DocumentPayload:
        return await self.repository.get_document(document_url)

    async def delete_document(self, document_url: str) -> None:
        await self.repository.delete_document(document_url)
