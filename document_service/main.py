
from fastapi import FastAPI
from document_service.routers.document import document_router
from fastapi import FastAPI, HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware
class LargeUploadMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.method == "POST":
            body = await request.body()
            if len(body) > 10 * 1024 * 1024 * 1024:  # 10GB
                raise HTTPException(413, "File too large")
        return await call_next(request)
    
app = FastAPI(title="Document Service")
app.add_middleware(LargeUploadMiddleware)  # ← ADD HERE (before routers)





app.include_router(document_router, prefix="/document", tags=["document"])

@app.get("/")
def root():
    return {"status": "Multi-controller ready"}
