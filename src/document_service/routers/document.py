from typing import Annotated, Optional
from fastapi import File, UploadFile, Form, APIRouter
from document_service.core.config import MONGO_URI
from document_service.db.document_repository import MongoDocumentRepository
from document_service.service import DocumentService
from document_service.models.documents import DocumentResponse

document_router = APIRouter()
document_repository = MongoDocumentRepository(mongo_uri = MONGO_URI, db_name="documents", bucket_name="documents")
document_service = DocumentService(document_repository)


@document_router.post("/upload/", response_model=DocumentResponse)
async def upload_document(
    document: Annotated[UploadFile, File(...)], documentName: Optional[str] = Form(None)):
    return await document_service.upload_document(document, documentName) 

@document_router.delete("/delete/{document_id}")
async def delete_document(document_id: str):
    return await document_service.delete_document(document_id)

@document_router.get("/document/{document_id}")
async def get_document(document_id: str):
    return await document_service.get_document(document_id)

