from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from .schemas import AuditLogResponse

router = APIRouter(prefix="/history", tags=["Approval History"])

# In-memory audit log storage
audit_logs = []
log_counter = 0


def create_audit_log(approval_id: str, action: str, performed_by: str, details: dict = None):
    """Helper function to create audit log entries"""
    global log_counter
    log_counter += 1
    
    log_entry = {
        "id": f"LOG-{log_counter:06d}",
        "approval_id": approval_id,
        "action": action,
        "performed_by": performed_by,
        "timestamp": datetime.now(),
        "details": details or {}
    }
    
    audit_logs.append(log_entry)
    return log_entry


@router.get("/", response_model=List[AuditLogResponse])
async def get_all_audit_logs():
    """Get all audit logs"""
    return audit_logs


@router.get("/{approval_id}", response_model=List[AuditLogResponse])
async def get_approval_history(approval_id: str):
    """Get audit history for a specific approval request"""
    logs = [log for log in audit_logs if log["approval_id"] == approval_id]
    
    if not logs:
        raise HTTPException(status_code=404, detail="No history found for this approval ID")
    
    return logs


@router.get("/user/{user_id}", response_model=List[AuditLogResponse])
async def get_user_history(user_id: str):
    """Get all actions performed by a specific user"""
    logs = [log for log in audit_logs if log["performed_by"] == user_id]
    
    if not logs:
        raise HTTPException(status_code=404, detail="No history found for this user")
    
    return logs


@router.delete("/")
async def clear_audit_logs():
    """Clear all audit logs (use with caution)"""
    global audit_logs, log_counter
    audit_logs = []
    log_counter = 0
    return {"message": "All audit logs cleared"}
