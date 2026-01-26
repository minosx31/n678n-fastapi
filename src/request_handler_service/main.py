from dotenv import load_dotenv
from fastapi import FastAPI
import os

from .repo.process_repo import SupabaseProcessRepository
from .repo.request_repo import SupabaseRequestRepository
from .services import ApprovalEngineService, EnrichmentService, RequestService
from .router import RequestHandlerRouter

app = FastAPI(title="Request Handler Service")

load_dotenv()

# Example main application setup
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")
APPROVAL_ENGINE_URL = os.getenv("APPROVAL_ENGINE_URL")

process_repo = SupabaseProcessRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY
)
request_repo = SupabaseRequestRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY
)

approval_service = ApprovalEngineService(base_url=APPROVAL_ENGINE_URL)
enrichment_service = EnrichmentService(process_repo=process_repo)
request_service = RequestService(request_repo=request_repo)

router = RequestHandlerRouter(
    enrichment_service=enrichment_service,
    approval_service=approval_service,
    request_service=request_service
)

app.include_router(router, prefix="/request", tags=["request"])
