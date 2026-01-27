from fastapi import APIRouter, HTTPException, status

from .models.dtos.submit_approval_request import SubmitApprovalRequest
from .services import EnrichmentService, ApprovalEngineService, RequestService

class RequestHandlerRouter(APIRouter):
    def __init__(
        self,
        enrichment_service: EnrichmentService,
        approval_service: ApprovalEngineService,
        request_service: RequestService
    ):
        super().__init__()
        self.enrichment_service = enrichment_service
        self.approval_service = approval_service
        self.request_service = request_service
        self.add_api_route("/", self.handle_request, methods=["POST"])
        self.add_api_route("/ping", self.ping, methods=["GET"])

    async def handle_request(self, request: SubmitApprovalRequest):
        try:
            print("Starting request handle.")
            internal_request_id = await self.request_service.insert_request(request)
            print("Request inserted successfully.")
            enriched_request = await self.enrichment_service.enrich_request(request, internal_request_id)
            print("Request enriched successfully.")
            print(enriched_request.policies)
            print(enriched_request.riskDefinitions)
            print(enriched_request.referenceDocuments)
            print(enriched_request.formDefinitions)
            result = await self.approval_service.send_request(enriched_request)
            print("Request sent to approval engine successfully.")
            return {"status": "success", "approvalEngine": result}
        except ValueError as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(exc),
            )
        except Exception as exc:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=str(exc),
            )

    async def ping(self):
        return {"status": "pong"}
