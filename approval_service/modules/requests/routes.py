from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
from .schemas import ApprovalRequest, ApprovalResponse, ApprovalUpdate

router = APIRouter(prefix="/requests", tags=["Approval Requests"])

# In-memory storage
approvals_db = {}
approval_counter = 0


@router.post("/", response_model=ApprovalResponse, status_code=201)
async def create_approval_request(request: ApprovalRequest):
    """Create a new approval request"""
    global approval_counter
    approval_counter += 1
    
    approval_id = f"APR-{approval_counter:04d}"
    approval_data = {
        "id": approval_id,
        "requester": request.requester,
        "description": request.description,
        "amount": request.amount,
        "priority": request.priority,
        "status": "pending",
        "created_at": datetime.now(),
        "updated_at": None
    }
    
    approvals_db[approval_id] = approval_data
    return approval_data


@router.get("/", response_model=List[ApprovalResponse])
async def get_all_approval_requests(status: Optional[str] = None, priority: Optional[str] = None):
    """Get all approval requests with optional filtering"""
    results = list(approvals_db.values())
    
    if status:
        results = [r for r in results if r["status"] == status]
    
    if priority:
        results = [r for r in results if r["priority"] == priority]
    
    return results


@router.get("/{approval_id}", response_model=ApprovalResponse)
async def get_approval_request(approval_id: str):
    """Get a specific approval request by ID"""
    if approval_id not in approvals_db:
        raise HTTPException(status_code=404, detail="Approval request not found")
    return approvals_db[approval_id]


@router.patch("/{approval_id}", response_model=ApprovalResponse)
async def update_approval_request(approval_id: str, update: ApprovalUpdate):
    """Update an approval request"""
    if approval_id not in approvals_db:
        raise HTTPException(status_code=404, detail="Approval request not found")
    
    approval = approvals_db[approval_id]
    
    if update.description is not None:
        approval["description"] = update.description
    if update.amount is not None:
        approval["amount"] = update.amount
    if update.priority is not None:
        approval["priority"] = update.priority
    
    approval["updated_at"] = datetime.now()
    
    return approval


@router.post("/{approval_id}/approve")
async def approve_request(approval_id: str, approver: str):
    """Approve an approval request"""
    if approval_id not in approvals_db:
        raise HTTPException(status_code=404, detail="Approval request not found")
    
    approvals_db[approval_id]["status"] = "approved"
    approvals_db[approval_id]["approver"] = approver
    approvals_db[approval_id]["approved_at"] = datetime.now()
    approvals_db[approval_id]["updated_at"] = datetime.now()
    
    return {"message": "Approval request approved", "approval": approvals_db[approval_id]}


@router.post("/{approval_id}/reject")
async def reject_request(approval_id: str, approver: str, reason: Optional[str] = None):
    """Reject an approval request"""
    if approval_id not in approvals_db:
        raise HTTPException(status_code=404, detail="Approval request not found")
    
    approvals_db[approval_id]["status"] = "rejected"
    approvals_db[approval_id]["approver"] = approver
    approvals_db[approval_id]["rejected_at"] = datetime.now()
    approvals_db[approval_id]["updated_at"] = datetime.now()
    
    if reason:
        approvals_db[approval_id]["rejection_reason"] = reason
    
    return {"message": "Approval request rejected", "approval": approvals_db[approval_id]}


@router.delete("/{approval_id}")
async def delete_approval_request(approval_id: str):
    """Delete an approval request"""
    if approval_id not in approvals_db:
        raise HTTPException(status_code=404, detail="Approval request not found")
    
    del approvals_db[approval_id]
    return {"message": "Approval request deleted"}
