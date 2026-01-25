
from pydantic import BaseModel


class DocumentResponse(BaseModel):
    document_id: str
    documentname: str
    content_type: str

class DocumentInfo(BaseModel):
    document_id: str
    documentname: str
    length: int
    upload_date: str
