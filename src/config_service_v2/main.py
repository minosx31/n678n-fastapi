
from fastapi import FastAPI
from config_service_v2.routers.config import config_router
from config_service_v2.routers.context import context_router

app = FastAPI(title="Config Service and Process Service")

app.include_router(config_router, prefix="/config", tags=["config"])
app.include_router(context_router, prefix="/context", tags=["context"])
@app.get("/")
def root():
    return {"status": "Multi-controller ready"}
