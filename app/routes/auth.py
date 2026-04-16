from datetime import datetime
import uuid

from fastapi import APIRouter

from app.database import api_keys
from app.models import APIKeyResponse

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/generate", response_model=APIKeyResponse)
def generate_api_key():
    new_api_key = str(uuid.uuid4())

    api_keys[new_api_key] = {
        "created_at": datetime.utcnow(),
        "request_count": 0,
    }

    return {"api_key": new_api_key}
