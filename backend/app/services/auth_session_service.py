from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import(
    generate_refresh_token,
    hash_refresh_token,
)
from app.models import User, AuthSession, RefreshToken


REFRESH_SESSION_DURATION_DAYS = 7


class SesionUsuarioInvalidaError(Exception):
    pass

class CambioPasswordObligatorioError(Exception):
    pass


def create_auth_session(
    db: Session,
    user: User 
) -> tuple[AuthSession, str]:

    # Conservar los datos del usuario autenticado
    user_id = user.id
    version_original = user.token_version

    # Recuperar y bloquear el registro del usuario
    consulta = (
        select(User)
        .where(User.id == user_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )

    user = db.scalar(consulta)

    # Verificar que el usuario siga disponible
    if user is None or not user.active:
        raise SesionUsuarioInvalidaError(
            "El usuario no está disponible."
        )

    # Verificar que sus credenciales sigan vigentes
    if user.token_version != version_original:
        raise SesionUsuarioInvalidaError(
            "Las credenciales ya no son válidas"
        )

    # Impedir sesiones normales con contraseña temporal
    if user.must_change_password:
        raise CambioPasswordObligatorioError(
            "El usuario debe cambiar su contraseña."
        )

    # Establecer la duración de la sesión
    now = datetime.now(timezone.utc)

    # Crear la sesión de autenticación
    auth_session = AuthSession(
        user_id=user.id,
        token_version=user.token_version,
        created_at=now,
        expires_at=now + timedelta(
            days=REFRESH_SESSION_DURATION_DAYS
        ),
        revoked_at=None,
    )

    db.add(auth_session)
    db.flush()

    # Generar el refresh token y su hash
    refresh_token = generate_refresh_token()
    token_hash = hash_refresh_token(refresh_token)

    # Almacenar únicamente el hash del refresh token
    refresh_token_record = RefreshToken(
        session_id=auth_session.id,
        token_hash=token_hash,
        created_at=now,
        used_at=None,
    )

    db.add(refresh_token_record)
    db.flush()

    return auth_session, refresh_token



