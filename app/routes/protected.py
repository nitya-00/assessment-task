from fastapi import APIRouter

from app.models import MessageResponse

router = APIRouter(tags=["Protected"])


@router.get("/protected", response_model=MessageResponse)
def protected():
    return {"message": "You have access to protected data!"}
