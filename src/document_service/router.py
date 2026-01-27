from io import BytesIO
from typing import Annotated, Optional
from fastapi import File, UploadFile, Form, APIRouter, Query, HTTPException
from fastapi.responses import StreamingResponse

from .service import DocumentService
from .models import DocumentResponse

class DocumentRouter(APIRouter):
    def __init__(self, service: DocumentService):
        super().__init__()
        self.service = service
        self.add_api_route("/upload/", self.upload_document, methods=["POST"], response_model=DocumentResponse)
        self.add_api_route("/by-url", self.get_document, methods=["GET"])
        self.add_api_route("/delete", self.delete_document, methods=["DELETE"])
        self.add_api_route("/ping", self.ping, methods=["GET"])

    async def upload_document(
        self,
        document: Annotated[UploadFile, File(...)],
        documentName: Optional[str] = Form(None)
    ):
        return await self.service.upload_document(document, documentName)
    
    async def get_document(self, document_url: str = Query(..., alias="url")):
        try:
            document = await self.service.get_document(document_url)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        filename = document.filename or "document"
        media_type = document.content_type or "application/octet-stream"
        content = document.content or b""

        headers = {
            "Content-Disposition": f"attachment; filename=\"{filename}\"",
            "X-Document-URL": document_url,
            "X-Document-Length": str(document.length),
            "X-Document-Upload-Date": document.upload_date.isoformat(),
        }

        return StreamingResponse(
            BytesIO(content),
            media_type=media_type,
            headers=headers,
        )

    async def delete_document(self, document_url: str = Query(..., alias="url")):
        try:
            await self.service.delete_document(document_url)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except FileNotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return {"status": "deleted"}

    async def ping(self):
        return {"status": "pong"}
