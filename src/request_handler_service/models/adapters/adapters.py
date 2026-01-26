from typing import Any, Dict

from ..domain.domain_models import (
    EnrichedApprovalRequest,
    SubmittedApprovalRequest,
)
from ..dtos.approval_engine_request import (
    ApprovalEngineRequest,
)
from ..dtos.submit_approval_request import (
    SubmitApprovalRequest,
)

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

__all__ = [
    "SubmitApprovalRequestAdapter",
    "ApprovalEngineRequestAdapter",
]
