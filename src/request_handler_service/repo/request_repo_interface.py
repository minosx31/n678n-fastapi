from abc import ABC, abstractmethod

from ..models.db.request import RequestRecord
from ..models.dtos.submit_approval_request import SubmitApprovalRequest

class RequestRepository(ABC):
	@abstractmethod
	async def insert_request(self, request: SubmitApprovalRequest) -> RequestRecord:
		pass
