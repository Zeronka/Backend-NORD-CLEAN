from fastapi import APIRouter
from fastapi import Depends

from app.auth.jwt import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me")
def get_me(
    current_user: str = Depends(get_current_user)
):

    return {
        "current_user": current_user
    }