
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import verify_password, hash_password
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

class PasswordReutilizadaError(Exception):
    pass


def change_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str
) -> None:

    # Verificar la contraseña actual
    if not verify_password(
        current_password,
        user.password_hash
    ):
        raise CredencialesInvalidasError("La contraseña actual es incorrecta.")

    # Impedir reutilizar la misma contraseña
    if verify_password(
        new_password,
        user.password_hash
    ):
        raise PasswordReutilizadaError("La contraseña nueva debe ser diferente")

    # Generar el hash de la nueva contraseña
    user.password_hash = hash_password(new_password)

    # Desactivar el cambio obligatorio
    user.must_change_password = False

    # Enviar cambios a Postgre
    db.flush()





