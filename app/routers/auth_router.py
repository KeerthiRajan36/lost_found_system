from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session


from app.database.database import get_db

from app.schemas import user
from app.schemas.user import (
    UserRegister,
    UserResponse,
    UserLogin,
    TokenResponse
)


from app.services.auth_service import (
    register_user,
    login_user
)



router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)



@router.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):

    result = register_user(
        db,
        user
    )


    if not result:

        raise HTTPException(
            400,
            "Email already registered"
        )


    return result





@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):


    token = login_user(
        db,
        form_data.username,
        form_data.password
    )


    if not token:

        raise HTTPException(
            401,
            "Invalid credentials"
        )


    return {

        "access_token":token,

        "token_type":"bearer"

    }