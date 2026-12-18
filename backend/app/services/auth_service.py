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

    user = db.scalar(consulta.execution_options(populate_existing=True))

    if user is None:
        raise CredencialesInvalidasError(
            "Credenciales incorrectas."
        )

    user_id = user.id
    version_autenticada = user.token_version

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

    # Recuperar el usuario bajo bloqueo
    usuario_bloqueado = db.scalar(
        select(User)
        .where(User.id == user_id)
        .with_for_update(of=User)
        .execution_options(populate_existing=True)
    )

    # Verificar que el usuario todavía exista
    if usuario_bloqueado is None:
        raise CredencialesInvalidasError(
            "Credenciales incorrectas"
        )

    # Verificar que permanezca activo
    if not usuario_bloqueado.active:
        raise UsuarioInactivoError(
            "Usuario inactivo"
        )

    # Verificar que la versión autenticada no haya cambiado
    if usuario_bloqueado.token_version != version_autenticada:
        raise CredencialesInvalidasError(
            "Credenciales incorrectas"
        )

    return usuario_bloqueado

class PasswordReutilizadaError(Exception):
    pass


def change_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str
) -> None:

    version_original = user.token_version

    consulta = (
        select(User)
        .where(User.id == user.id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    user = db.scalar(consulta)

    if user is None or not user.active:
        raise UsuarioInactivoError("El usuario no está disponible")

    if user.token_version != version_original:
        raise UsuarioInactivoError("La sesión ya no es válida")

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

    user.token_version += 1

    # Enviar cambios a Postgre
    db.flush()





