from fastapi import APIRouter, HTTPException
from typing import List
from datetime import datetime
from .schemas import WorkflowCreate, WorkflowResponse, WorkflowUpdate, WorkflowStep

router = APIRouter(prefix="/workflows", tags=["Workflows"])

# In-memory storage for workflows
workflows_db = {
    "WF-0001": {
        "id": "WF-0001",
        "name": "Standard Approval",
        "description": "Standard approval workflow for general requests",
        "steps": [
            {"step_number": 1, "name": "Manager Review", "approver_role": "manager", "required": True, "timeout_hours": 24},
            {"step_number": 2, "name": "Director Approval", "approver_role": "director", "required": True, "timeout_hours": 48}
        ],
        "is_active": True,
        "created_at": datetime.now(),
        "updated_at": None
    }
}
workflow_counter = 1


@router.post("/", response_model=WorkflowResponse, status_code=201)
async def create_workflow(workflow: WorkflowCreate):
    """Create a new approval workflow"""
    global workflow_counter
    workflow_counter += 1
    
    workflow_id = f"WF-{workflow_counter:04d}"
    workflow_data = {
        "id": workflow_id,
        "name": workflow.name,
        "description": workflow.description,
        "steps": [step.model_dump() for step in workflow.steps],
        "is_active": workflow.is_active,
        "created_at": datetime.now(),
        "updated_at": None
    }
    
    workflows_db[workflow_id] = workflow_data
    return workflow_data


@router.get("/", response_model=List[WorkflowResponse])
async def get_all_workflows(is_active: bool = None):
    """Get all workflows with optional filtering by active status"""
    results = list(workflows_db.values())
    
    if is_active is not None:
        results = [w for w in results if w["is_active"] == is_active]
    
    return results


@router.get("/{workflow_id}", response_model=WorkflowResponse)
async def get_workflow(workflow_id: str):
    """Get a specific workflow by ID"""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflows_db[workflow_id]


@router.put("/{workflow_id}", response_model=WorkflowResponse)
async def update_workflow(workflow_id: str, update: WorkflowUpdate):
    """Update an existing workflow"""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    workflow = workflows_db[workflow_id]
    
    if update.name is not None:
        workflow["name"] = update.name
    if update.description is not None:
        workflow["description"] = update.description
    if update.steps is not None:
        workflow["steps"] = [step.model_dump() for step in update.steps]
    if update.is_active is not None:
        workflow["is_active"] = update.is_active
    
    workflow["updated_at"] = datetime.now()
    
    return workflow


@router.delete("/{workflow_id}")
async def delete_workflow(workflow_id: str):
    """Delete a workflow"""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    del workflows_db[workflow_id]
    return {"message": f"Workflow {workflow_id} deleted successfully"}


@router.post("/{workflow_id}/activate")
async def activate_workflow(workflow_id: str):
    """Activate a workflow"""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    workflows_db[workflow_id]["is_active"] = True
    workflows_db[workflow_id]["updated_at"] = datetime.now()
    
    return {"message": "Workflow activated", "workflow": workflows_db[workflow_id]}


@router.post("/{workflow_id}/deactivate")
async def deactivate_workflow(workflow_id: str):
    """Deactivate a workflow"""
    if workflow_id not in workflows_db:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    workflows_db[workflow_id]["is_active"] = False
    workflows_db[workflow_id]["updated_at"] = datetime.now()
    
    return {"message": "Workflow deactivated", "workflow": workflows_db[workflow_id]}
