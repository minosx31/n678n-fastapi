from fastapi import HTTPException, Request
from starlette.middleware.base import BaseHTTPMiddleware

class LargeUploadMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.method == "POST":
            body = await request.body()
            if len(body) > 10 * 1024 * 1024 * 1024:  # 10GB
                raise HTTPException(413, "File too large")
        return await call_next(request)
