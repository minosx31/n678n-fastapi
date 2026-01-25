from dotenv import load_dotenv
from fastapi import FastAPI
import os

from src.document_service.repo.document_repo import SupabaseDocumentRepository
from src.document_service.service import DocumentService
from src.document_service.router import DocumentRouter
import src.document_service.middleware as middleware

app = FastAPI(title="Document Service")

load_dotenv()

# Example main application setup
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")
SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET", "documents")

repo = SupabaseDocumentRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY,
    bucket_name=SUPABASE_BUCKET,
)
service = DocumentService(repo)
document_router = DocumentRouter(service)

app.add_middleware(middleware.LargeUploadMiddleware)
app.include_router(document_router, prefix="/document", tags=["document"])
