from fastapi import APIRouter, Depends


from app.dependencies.auth import (
    get_current_user
)


from app.schemas.user import (
    UserResponse
)



router = APIRouter(
    prefix="/users",
    tags=["Users"]
)



@router.get(
    "/profile",
    response_model=UserResponse
)
def profile(
    user=Depends(get_current_user)
):

    return user