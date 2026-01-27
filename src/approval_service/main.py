
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from .routers.approval import approval_router

app = FastAPI(title="Approval Service")

app.include_router(approval_router, prefix="/approval", tags=["approval"])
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
