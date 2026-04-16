from fastapi import Request
from fastapi.responses import JSONResponse

from app.database import api_keys
from app.rate_limiter import is_allowed


async def rate_limit_middleware(request: Request, call_next):
    open_routes = {"/docs", "/openapi.json", "/redoc", "/favicon.ico"}
    if request.url.path.startswith("/auth") or request.url.path in open_routes:
        return await call_next(request)

    api_key = request.headers.get("x-api-key")

    if not api_key:
        return JSONResponse(status_code=401, content={"detail": "Missing API Key"})

    if api_key not in api_keys:
        return JSONResponse(status_code=403, content={"detail": "Invalid API Key"})

    if not is_allowed(api_key):
        return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

    api_keys[api_key]["request_count"] += 1

    response = await call_next(request)
    return response
