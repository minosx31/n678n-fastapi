from typing import List
from fastapi import APIRouter
from fastapi.params import Depends
import httpx

from ..url import AuditUrlBuilder
from ..core.config import APPROVAL_SERVICE_BASE_URL, SUPABASE_URL, SUPABASE_SECRET_KEY
from ..db.audit_repository import SupabaseAuditRepository
from ..db.request_repository import SupabaseRequestRepository
from ..db.request_repository import SupabaseRequestRepository
from ..models.apimodels import ExecutionPayload, N8nApprovalResult, WebhookPayload
from ..models.dbmodels import AuditRecord
from ..service import ApprovalService
from ..utils.http_client import http_client

approval_router = APIRouter()
audit_repository = SupabaseAuditRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY,
)

request_repository = SupabaseRequestRepository(
    supabase_url=SUPABASE_URL,
    supabase_key=SUPABASE_SECRET_KEY)

approval_service = ApprovalService(
    audit_repository=audit_repository,
    request_repository=request_repository)

auditUrlBuilder = AuditUrlBuilder(base_url=APPROVAL_SERVICE_BASE_URL)

def get_approval_service():
    return approval_service


# approve 
@approval_router.post("/update_approval_status", response_model=dict)
async def update_approval(approval_data: List[N8nApprovalResult], approval_service = Depends(get_approval_service)):
    # 1. From approval request - extract decisionpayload + executionpayload
    # 2. Upload to audit log to audit log table
    approval_data = approval_data[0]
    execution_payload = approval_data.executionPayload 
    decision_payload = approval_data.decisionPayload
    internal_request_id = approval_data.executionPayload.requestContext.requestId
    audit_record = AuditRecord.from_execution_payload(execution_payload)
    result = await approval_service.upload_audit_log(audit_record)
    auditId = result["audit_id"]
    requestRecord = await approval_service.get_request(internal_request_id) # RequestRecord
    webhook_url = requestRecord["webhook_url"]
    print("webhook_url:", webhook_url)


    payload = WebhookPayload(
        decisionPayload=decision_payload.model_dump(),
        auditUrl=auditUrlBuilder.build_audit_url(auditId),
        requestId=requestRecord["external_request_id"]
    )
    print(payload.model_dump())
    try:
        response = await http_client.post(webhook_url, json=payload.model_dump())
        print("webhook response:", response)
        return {"status": "success",  "webhook": webhook_url}
    except httpx.HTTPStatusError as e:
        return {"status": "failed", "code": e.response.status_code, "webhook": webhook_url}

@approval_router.post("/audit_upload", response_model=dict)
async def audit_upload(data:ExecutionPayload, approval_service = Depends(get_approval_service)):

    audit_record = AuditRecord.from_execution_payload(data)
    converted_data = audit_record
    print("audit_record:", audit_record)
    print("data:", data)
    result = await approval_service.upload_audit_log(converted_data)
    return result

@approval_router.get("/audit/{audit_id}", response_model=dict)
async def get_audit_log(audit_id: str, approval_service = Depends(get_approval_service)):
    result = await approval_service.get_audit_log_by_id(audit_id)
    return result
   