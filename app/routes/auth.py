from fastapi import APIRouter

from app.schemas.auth import LoginRequest
from app.core.security import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(data: LoginRequest):

    token = create_access_token(
        {
            "username": data.username,
            "role": "store_manager"
        }
    )

    return {
        "token": token,
        "token_type": "Bearer"
    }