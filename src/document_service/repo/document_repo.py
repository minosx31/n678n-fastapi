import asyncio
import uuid
from datetime import datetime, timezone
from typing import Optional, Tuple
from inspect import iscoroutine
from urllib.parse import urlparse
from supabase import AsyncClient, acreate_client

from src.document_service.models.documents import DocumentPayload
from src.document_service.repo.document_repo_interface import DocumentRepository

class SupabaseDocumentRepository(DocumentRepository):
    def __init__(self, supabase_url: str, supabase_key: str, bucket_name: str):
        self.supabase_url = supabase_url
        self.supabase_key = supabase_key
        self.bucket_name = bucket_name
        self.client: Optional[AsyncClient] = None
        self.bucket = None

    async def _ensure_client(self) -> None:
        if not self.client:
            self.client = await acreate_client(self.supabase_url, self.supabase_key)
            self.bucket = self.client.storage.from_(self.bucket_name)

    def disconnect(self):
        if not self.client:
            return
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            asyncio.run(self.client.close())
        else:
            loop.create_task(self.client.close())

    def _parse_datetime(self, value: Optional[str]) -> datetime:
        if not value:
            return datetime.now(timezone.utc)
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return datetime.now(timezone.utc)

    def _extract_path_from_url(self, document_url: str) -> str:
        parsed = urlparse(document_url)
        path = parsed.path.lstrip("/")
        if not path:
            raise ValueError("Invalid document URL")

        parts = path.split("/")
        if "object" in parts:
            index = parts.index("object")
            if len(parts) > index + 3:
                bucket = parts[index + 2]
                object_path = "/".join(parts[index + 3:])
                if bucket and object_path:
                    return object_path

        if self.bucket_name in parts:
            bucket_index = parts.index(self.bucket_name)
            object_path = "/".join(parts[bucket_index + 1:])
            if object_path:
                return object_path

        return "/".join(parts)

    async def _build_public_url(self, path: str) -> str:
        try:
            public_result = self.bucket.get_public_url(path)
            if iscoroutine(public_result):
                public_result = await public_result
        except Exception:
            public_result = None

        if isinstance(public_result, dict):
            public_url = (
                public_result.get("publicUrl")
                or public_result.get("publicURL")
                or public_result.get("public_url")
            )
        else:
            public_url = public_result

        if public_url:
            return public_url

        supabase_url = self.supabase_url.rstrip("/")
        return f"{supabase_url}/storage/v1/object/public/{self.bucket_name}/{path}"

    def _resolve_content_type(self, metadata: dict) -> str:
        if not metadata:
            return "application/octet-stream"
        return (
            metadata.get("mimetype")
            or metadata.get("contentType")
            or metadata.get("content-type")
            or "application/octet-stream"
        )

    async def _get_object_by_path(self, path: str) -> Tuple[dict, str]:
        await self._ensure_client()

        if not path:
            raise ValueError("Invalid document URL")

        if "/" in path:
            folder, name = path.rsplit("/", 1)
        else:
            folder, name = "", path

        items = await self.bucket.list(path=folder)
        for item in items or []:
            if item.get("name") == name:
                return item, path

        raise FileNotFoundError("Document not found")

    async def get_document(self, document_url: str) -> DocumentPayload:
        path = self._extract_path_from_url(document_url)
        item, path = await self._get_object_by_path(path)
        file_bytes = await self.bucket.download(path)
        metadata = item.get("metadata") or {}
        length = (
            metadata.get("size")
            or metadata.get("contentLength")
            or metadata.get("content-length")
            or 0
        )
        try:
            length = int(length)
        except (TypeError, ValueError):
            length = 0

        upload_date = self._parse_datetime(
            item.get("created_at") or item.get("updated_at")
        )
        filename = item.get("name") or path.split("/")[-1]
        content_type = self._resolve_content_type(metadata)

        return DocumentPayload(
            document_url=document_url,
            filename=filename,
            length=length,
            upload_date=upload_date,
            content_type=content_type,
            content=file_bytes,
        )

    async def upload_document(self, document, documentname: Optional[str] = None) -> str:
        await self._ensure_client()

        document_id = uuid.uuid4().hex
        filename = documentname or getattr(document, "filename", None) or document_id
        path = f"{document_id}/{filename}"

        content_type = getattr(document, "content_type", None) or "application/octet-stream"
        data = await document.read()

        await self.bucket.upload(
            path,
            data,
            file_options={"content-type": content_type, "upsert": False},
        )
        return await self._build_public_url(path)

    async def delete_document(self, document_url: str) -> None:
        path = self._extract_path_from_url(document_url)
        _, path = await self._get_object_by_path(path)
        await self.bucket.remove([path])
