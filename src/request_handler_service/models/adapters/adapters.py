from typing import Any, Dict

from ..domain.domain_models import (
    EnrichedApprovalRequest,
    SubmittedApprovalRequest,
    ProcessDomain,
)
from ..dtos.approval_engine_request import (
    ApprovalEngineRequest,
)
from ..dtos.submit_approval_request import (
    SubmitApprovalRequest,
)
from ..db.process import Process

def _model_to_dict(model: Any) -> Dict[str, Any]:
    if hasattr(model, "model_dump"):
        return model.model_dump()
    if hasattr(model, "dict"):
        return model.dict()
    return dict(model)

class SubmitApprovalRequestAdapter:
    def to_domain_model(self, data: SubmitApprovalRequest) -> SubmittedApprovalRequest:
        payload = _model_to_dict(data)
        return SubmittedApprovalRequest(**payload)

class ApprovalEngineRequestAdapter:
    def to_engine_request(
        self,
        domain_model: EnrichedApprovalRequest,
    ) -> ApprovalEngineRequest:
        payload = _model_to_dict(domain_model)
        payload.pop("enrichedAt", None)
        request_context = payload.get("requestContext", {})
        request_context.pop("webhookUrl", None)
        payload["requestContext"] = request_context
        return ApprovalEngineRequest(**payload)

class ProcessAdapter:
    def to_domain_model(self, data: Process) -> ProcessDomain:
        payload = _model_to_dict(data)
        
        return ProcessDomain(
            process_id=payload.get("process_id"),
            name=payload.get("name"),
            description=payload.get("description"),
            version=payload.get("version"),
            created_by=payload.get("created_by"),
            created_at=payload.get("created_at"),
            policies=payload.get("policies") or [],
            risk_definitions=payload.get("risk_definitions") or [],
            reference_documents=payload.get("reference_documents") or [],
            form_definitions=payload.get("form_definitions") or [],
        )

__all__ = [
    "SubmitApprovalRequestAdapter",
    "ApprovalEngineRequestAdapter",
    "ProcessAdapter",
]
