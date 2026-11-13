
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import verify_password
from app.models import User, UserProfile


class CredencialesInvalidasError(Exception):
    pass


class UsuarioInactivoError(Exception):
    pass


def authenticate_user(
    db: Session,
    numero_documento: str,
    password: str
) -> User:

    consulta = (
        select(User)
        .join(
            UserProfile,
            User.user_profile_id == UserProfile.id
        )
        .where(
            UserProfile.numero_documento == numero_documento
        )
    )

    user = db.scalar(consulta)

    if user is None:
        raise CredencialesInvalidasError(
            "Credenciales incorrectas."
        )

    if not verify_password(
        password,
        user.password_hash
    ):
        raise CredencialesInvalidasError(
            "Credenciales incorrectas."
        )

    if not user.active:
        raise UsuarioInactivoError(
            "El usuario está desactivado."
        )

    return user





