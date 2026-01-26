import httpx
from typing import Optional


class HttpClient:
    def __init__(self):
        self.client: Optional[httpx.AsyncClient] = None
    
    async def get(self, url: str) -> dict:
        if not self.client:
            self.client = httpx.AsyncClient(timeout=30.0)
        resp = await self.client.get(url)
        resp.raise_for_status()
        return resp.json()
    
    async def post(self, url: str, json: dict) -> dict:
        if not self.client:
            self.client = httpx.AsyncClient(timeout=30.0)
        resp = await self.client.post(url, json=json)
        resp.raise_for_status()
        return resp.json()
    
    async def close(self):
        if self.client:
            await self.client.aclose()
            self.client = None

http_client = HttpClient()

