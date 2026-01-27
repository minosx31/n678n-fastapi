from typing import Any, Dict

from ..domain.domain_models import (
    EnrichedApprovalRequest,
    SubmittedApprovalRequest,
    ProcessDomain,
    Policy,
    RiskDefinition,
    ReferenceDocument,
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
        
        # Serialize policies to typed models, handling flexible field mapping
        policies = []
        for policy_dict in (payload.get("policies") or []):
            try:
                policies.append(Policy(**policy_dict))
            except Exception:
                # Skip policies that don't match the schema
                pass
        
        # Serialize risk_definitions to typed models
        risk_definitions = []
        for risk_dict in (payload.get("risk_definitions") or []):
            try:
                risk_definitions.append(RiskDefinition(**risk_dict))
            except Exception:
                # Skip risk definitions that don't match the schema
                pass
        
        # Serialize reference_documents to typed models
        reference_documents = []
        for doc_dict in (payload.get("reference_documents") or []):
            try:
                reference_documents.append(ReferenceDocument(**doc_dict))
            except Exception:
                # Skip documents that don't match the schema
                pass
        
        return ProcessDomain(
            process_id=payload.get("process_id"),
            name=payload.get("name"),
            description=payload.get("description"),
            version=payload.get("version"),
            created_by=payload.get("created_by"),
            created_at=payload.get("created_at"),
            policies=policies,
            risk_definitions=risk_definitions,
            reference_documents=reference_documents,
        )

__all__ = [
    "SubmitApprovalRequestAdapter",
    "ApprovalEngineRequestAdapter",
    "ProcessAdapter",
]
