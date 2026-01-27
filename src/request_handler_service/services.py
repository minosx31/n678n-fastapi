import asyncio
from datetime import datetime, timezone
from typing import Any, Dict, Optional

import httpx

from .models.adapters.adapters import (
    ApprovalEngineRequestAdapter,
    SubmitApprovalRequestAdapter,
    ProcessAdapter,
)
from .models.domain.domain_models import EnrichedApprovalRequest, InternalRequestContext
from .models.dtos.submit_approval_request import SubmitApprovalRequest
from .repo.process_repo_interface import ProcessRepository
from .repo.request_repo_interface import RequestRepository

class ApprovalEngineService:
    def __init__(
        self,
        base_url: str,
        timeout_seconds: float = 10.0,
        max_retries: int = 3,
        backoff_base_seconds: float = 0.5,
        backoff_max_seconds: float = 5.0,
    ):
        if not base_url:
            raise ValueError("Approval engine base_url is required")
        self.base_url = base_url
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.backoff_base_seconds = backoff_base_seconds
        self.backoff_max_seconds = backoff_max_seconds
        self.adapter = ApprovalEngineRequestAdapter()

    async def send_request(
        self,
        request: EnrichedApprovalRequest,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        engine_request = self.adapter.to_engine_request(request)
        payload = engine_request.model_dump()
        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            last_error: Optional[Exception] = None
            for attempt in range(self.max_retries + 1):
                try:
                    response = await client.post(
                        self.base_url,
                        json=payload,
                        headers=headers,
                    )
                    if response.status_code >= 500 or response.status_code == 429:
                        response.raise_for_status()
                    response.raise_for_status()
                    try:
                        return response.json()
                    except ValueError:
                        return {"status_code": response.status_code, "body": response.text}
                except (httpx.RequestError, httpx.HTTPStatusError) as exc:
                    last_error = exc
                    if attempt >= self.max_retries:
                        break
                    if isinstance(exc, httpx.HTTPStatusError):
                        status_code = exc.response.status_code
                        if status_code < 500 and status_code != 429:
                            break
                    backoff = min(
                        self.backoff_base_seconds * (2 ** attempt),
                        self.backoff_max_seconds,
                    )
                    await asyncio.sleep(backoff)
            if last_error:
                raise last_error
            raise RuntimeError("Approval engine request failed")

class RequestService:
    def __init__(self, request_repo: RequestRepository):
        self.request_repo = request_repo

    async def insert_request(self, request: SubmitApprovalRequest) -> str:
        request_context = await self.request_repo.insert_request(request)
        return request_context.internalRequestId

class EnrichmentService:
    def __init__(self, process_repo: ProcessRepository):
        self.process_repo = process_repo

    async def enrich_request(self, request: SubmitApprovalRequest, internal_request_id: str) -> EnrichedApprovalRequest:
        process = await self.process_repo.get_process_by_id(request.requestContext.processId)
        print(process.policies)
        print(process.risk_definitions)
        print(process.form_definitions)
        print(process.reference_documents)
        process_adapter = ProcessAdapter()
        process_domain = process_adapter.to_domain_model(process)
        print(process_domain.policies, process_domain.risk_definitions, process_domain.reference_documents, process_domain.form_definitions)
        adapter = SubmitApprovalRequestAdapter()
        submitted = adapter.to_domain_model(request)

        internal_request_context = InternalRequestContext(
            requestId=internal_request_id,
            processId=submitted.requestContext.processId,
            webhookUrl=submitted.requestContext.webhookUrl,
            submittedBy=submitted.requestContext.submittedBy,
            submittedAt=submitted.requestContext.submittedAt,
        )

        return EnrichedApprovalRequest(
            requestContext=internal_request_context,
            formData=submitted.formData,
            policies=process_domain.policies or [],
            riskDefinitions=process_domain.risk_definitions or [],
            referenceDocuments=process_domain.reference_documents or [],
            enrichedAt=datetime.now(timezone.utc),
        )
