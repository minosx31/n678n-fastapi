from fastapi import UploadFile, HTTPException
from pymongo import MongoClient
from gridfs import GridFSBucket
from typing import Optional
from bson import ObjectId
import os
from document_service.db.document_repository import DocumentRepository
from document_service.models.documents import DocumentResponse, DocumentInfo

class DocumentService:
    def __init__(self, repository: DocumentRepository):
        self.repository = repository

    
    async def upload_document(self, file: UploadFile, filename: Optional[str] = None) -> DocumentResponse:
        document_id = await self.repository.upload_document(file, filename)
        print("test",document_id)
        print(type(document_id))
        return DocumentResponse(
            document_id=str(document_id),
            documentname= filename or file.filename or "",
            content_type=file.content_type or ""
        )
    
    async def delete_document(self, file_id: str):
        await self.repository.delete_document(file_id)
        
    
    async def get_document(self, file_id: str):
        document = await self.repository.get_document(file_id)
        return DocumentInfo(
            document_id=str(document["_id"]),
            documentname=document["filename"],
            length=document["length"],
            upload_date=document["uploadDate"].isoformat()
        )
    



