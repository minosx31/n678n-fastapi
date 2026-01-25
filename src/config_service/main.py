from fastapi import FastAPI
from config_service.modules.workflows import router as workflows_router
from config_service.modules.users import router as users_router

app = FastAPI(
    title="Configuration Service",
    description="Service for managing workflows, users, and system configuration",
    version="1.0.0"
)

# Include module routers
app.include_router(workflows_router)
app.include_router(users_router)


@app.get("/")
async def root():
    """Configuration Service root endpoint"""
    return {
        "service": "Configuration Service",
        "status": "running",
        "modules": ["workflows", "users"]
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "config_service"}
