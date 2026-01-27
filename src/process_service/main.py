
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.process_service.routers.process import process_router

app = FastAPI(title="Config Service and Process Service")

app.include_router(process_router, prefix="/process", tags=["process"])

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=400,
        content={
            "action": "failed",
            "error": str(exc)  # Raw error message
        }
    )

@app.get("/")
def root():
    return {"status": "Multi-controller ready"}

@app.get("/ping")
def ping():
    return {"status": "pong"}
