from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.models import User
from app.core.jwt import create_access_token
from app.schemas.user import UserDetailResponse
from app.schemas.auth import LoginRequest, LoginResponse
from app.services.auth_service import (
    authenticate_user,
    CredencialesInvalidasError,
    UsuarioInactivoError,
)


router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)


@router.post("/login", response_model=LoginResponse)
def login(data:LoginRequest, db:Session=Depends(get_db)):
    try:
        user = authenticate_user(
            db,
            data.numero_documento,
            data.password
        )
    except (CredencialesInvalidasError, UsuarioInactivoError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token(user.id)

    return LoginResponse(
        access_token=token,
        must_change_password=user.must_change_password
    )


@router.get("/me", response_model=UserDetailResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user

