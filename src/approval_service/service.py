
from realtime import List
from approval_service.db.audit_repository import AuditRepository
from approval_service.db.request_repository import RequestRepository
from approval_service.models.dbmodels import AuditRecord


class ApprovalService: 
    def __init__(self, audit_repository: AuditRepository, request_repository: RequestRepository):
        self.audit_repository = audit_repository
        self.request_repository = request_repository

    async def upload_audit_log(self, audit_data) -> AuditRecord:
        return await self.audit_repository.upload_audit_log(audit_data)

    async def get_audit_log_by_id(self, audit_id: str) -> dict:
        return await self.audit_repository.get_audit_log_by_id(audit_id)
    
    async def list_audit_logs(self) -> List[dict]:
        return await self.audit_repository.get_all_audit_logs()
    
    async def get_request(self, internal_request_id: str):
        return await self.request_repository.get_request(internal_request_id)

