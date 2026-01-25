from abc import ABC, abstractmethod
from typing import Optional
from pymongo import AsyncMongoClient
from gridfs.asynchronous import AsyncGridFSBucket


class DocumentRepository(ABC):
    @abstractmethod
    async def get_document(self, document_id: str) -> dict:
        pass

    @abstractmethod
    async def upload_document(self, file, filename: Optional[str] = None) -> dict:
        pass

    @abstractmethod
    async def delete_document(self, document_id: str) -> None:
        pass


class MongoDocumentRepository(DocumentRepository):
    def __init__(self, mongo_uri: str, db_name: str, bucket_name: str):
        self.client = AsyncMongoClient(mongo_uri)
        self.db = self.client[db_name]
        self.bucket = AsyncGridFSBucket(self.db, bucket_name=bucket_name)

        
    
    def disconnect(self):
        if self.client:
            self.client.close()

    async def get_document(self, document_id: str) -> dict:
        document = await self.bucket.find_one({"_id": document_id})
        if not document:
            raise Exception("Document not found")
        return document

        
    async def upload_document(self, document, documentname: Optional[str] = None) -> str:
        document_id = await self.bucket.upload_from_stream(
            documentname or document.filename,
            document,
            metadata={
                "original_filename": document.filename,
                "content_type": document.content_type
            }
        )
        return document_id

    
    async def delete_document(self, document_id: str) -> None:
        await self.bucket.delete(document_id)


