from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session

from app.dependencies import (
    get_db, 
    get_current_user, 
    require_password_changed,
    require_roles
)
from app.models import User
from app.core.jwt import create_access_token
from app.schemas.user import UserDetailResponse
from app.schemas.auth import LoginRequest, LoginResponse, ChangePasswordRequest
from app.services.auth_service import (
    authenticate_user,
    change_password,
    CredencialesInvalidasError,
    UsuarioInactivoError,
    PasswordReutilizadaError
)
from app.services.auth_session_service import (
    create_auth_session,
    SesionUsuarioInvalidaError,
    CambioPasswordObligatorioError,
)


router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)


@router.post("/login", response_model=LoginResponse)
def login(
    data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
):

    try:
        # Autenticar y bloquear el usuario
        user = authenticate_user(
            db,
            data.numero_documento,
            data.password
        )

        # El login restringido no genera refresh token
        refresh_token = None

        # Crear sesión únicamente cuando el usuario
        # no tenga pendiente el cambio obligatorio
        if not user.must_change_password:

            _, refresh_token = create_auth_session(
                db,
                user
            )

        # Genera el access token
        access_token = create_access_token(
            user_id=user.id,
            token_version=user.token_version
        )

        # Construir la respuesta antes del commit
        resultado = LoginResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            must_change_password=user.must_change_password
        )

        # Confirmar la sesión y liberar el bloqueo
        db.commit()

    except (
        CredencialesInvalidasError,
        UsuarioInactivoError,
        SesionUsuarioInvalidaError,
        CambioPasswordObligatorioError
    ):
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"}
        ) from None

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error interno de autenticación"
        ) from None

    # Evitar el almacenamiento de las credenciales en caché
    response.headers["Cache-Control"] = "no-store"

    return resultado


@router.get("/me", response_model=UserDetailResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/change-password")
def change_my_password(
    data: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        change_password(
            db,
            current_user,
            data.current_password,
            data.new_password
        )

        db.commit()

    except CredencialesInvalidasError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contraseña actual es incorrecta"
        )

    except PasswordReutilizadaError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contraseña nueva debe ser diferente"
        )

    except UsuarioInactivoError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"}
        )

    return { "message": "Contraseña actualizada correctamente" }


@router.get("/test-protected")
def test_protected(
    current_user: User = Depends(require_password_changed)
):
    return {
        "message": "Acceso autorizado.",
        "user_id": current_user.id
    }


@router.get("/test-operator")
def test_operator(
    current_user: User = Depends(require_roles("OPERADOR"))
):
    return {
        "message": "Acceso autorizado para operador.",
        "user_id": current_user.id
    }


@router.get("/test-courier")
def test_courier(
    current_user: User = Depends(require_roles("MENSAJERO"))
):
    return {
        "message": "Acceso autorizado para mensajero.",
        "user_id": current_user.id
    }


@router.get("/test-admin")
def test_admin(
    current_user: User = Depends(require_roles("ADMIN"))
):
    return {
        "message": "Acceso autorizado para administrador.",
        "user_id": current_user.id
    }
