from fastapi import FastAPI

from app.middleware import rate_limit_middleware
from app.routes import auth, protected

app = FastAPI(title="API Key & Rate Limiting Service")
app.middleware("http")(rate_limit_middleware)
app.include_router(auth.router)
app.include_router(protected.router)
