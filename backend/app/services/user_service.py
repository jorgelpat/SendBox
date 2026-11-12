from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import generate_temporary_password, hash_password
from app.models import User, UserProfile
from app.schemas.user import UserCreate



class DocumentoDuplicadoError(Exception):
    pass


def create_user(db: Session, data: UserCreate) -> tuple[User, str]:

    # Comprobar si el documento ya existe
    consulta = select(UserProfile.id).where(
        UserProfile.numero_documento == data.profile.numero_documento
    )

    if db.scalar(consulta) is not None:
        raise DocumentoDuplicadoError(
            "El número de documento ya está registrado"
        )

    # Generar contraseña temporal segura
    temporary_password = generate_temporary_password()
    hashed_password = hash_password(temporary_password)

    # Crear perfil
    profile = UserProfile(
        **data.profile.model_dump()
    )

    db.add(profile)
    db.flush()

    # Crear usuario con identificador interno único
    user = User(
        user_profile_id=profile.id,
        username=f"usr_{profile.id}",
        password_hash=hashed_password,
        active=True,
        must_change_password=True
    )

    db.add(user)
    db.flush()

    return user, temporary_password



