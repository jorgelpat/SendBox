from collections.abc import Iterator, Callable

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.core.jwt import decode_access_token
from app.models import User, Role, UserRole


# Esto abre una sesión de base de datos y la cierra cuando termina
def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    ),
    db: Session = Depends(get_db)
) -> User:

    error_authentication = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar la autenticación",
        headers={"WWW-Authenticate": "Bearer"}
    )

    # Verificar que se envió un Bearer token
    if credentials is None:
        raise error_authentication

    # Validar el JWT y obtener el ID
    try:
        user_id, token_version = decode_access_token(
            credentials.credentials
        )
    except ValueError:
        raise error_authentication

    # Buscar el usuario en PostgreSQL
    user = db.get(User, user_id)

    if user is None:
        raise error_authentication

    # Comprobar que siga activo
    if not user.active:
        raise error_authentication

    if user.token_version != token_version:
        raise error_authentication

    return user



def require_password_changed(
    current_user: User = Depends(get_current_user)
) -> User:

    if current_user.must_change_password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Debe cambiar su contraseña antes de continuar."
        )

    return current_user


def require_roles(*allowed_roles: str) -> Callable:

    def check_roles(
        current_user: User = Depends(
            require_password_changed
        ),
        db: Session = Depends(get_db)
    ) -> User:

        # Consultar los roles asociados al usuario
        consulta = select(Role.name).join(
            UserRole,
            UserRole.role_id == Role.id
        ).where(UserRole.user_id == current_user.id)

        user_roles = set(db.scalars(consulta).all())

        # ADMIN hereda los permisos de OPERADOR
        if "ADMIN" in user_roles:
            user_roles.add("OPERADOR")

        # Comprobar si tiene un rol autorizado
        if not user_roles.intersection(allowed_roles):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tiene permisos para realizar esta acción"
            )

        return current_user

    return check_roles
        

