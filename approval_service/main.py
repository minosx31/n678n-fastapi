from fastapi import FastAPI
from approval_service.modules.requests import router as requests_router
from approval_service.modules.history import router as history_router

app = FastAPI(
    title="Approval Service",
    description="Service for managing approval requests and workflow",
    version="1.0.0"
)

# Include module routers
app.include_router(requests_router)
app.include_router(history_router)


@app.get("/")
async def root():
    """Approval Service root endpoint"""
    return {
        "service": "Approval Service",
        "status": "running",
        "modules": ["requests", "history"]
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "approval_service"}
