from datetime import datetime
from pydantic import BaseModel

class DocumentResponse(BaseModel):
    document_url: str

class DocumentPayload(BaseModel):
    document_url: str
    filename: str
    length: int
    upload_date: datetime
    content_type: str
    content: bytes
