from sqlalchemy import select

from app.database import SessionLocal
from app.models import User, UserProfile
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.security import verify_password



def probar_creacion_usuario():

    datos = UserCreate.model_validate({
        "profile": {
            "nombre": "Usuario de Prueba",
            "numero_documento": "999999999",
            "telefono": None,
            "correo": None
        }
    })

    with SessionLocal() as db:
        try:
            user, temporary_password = create_user(db, datos)
            
            print("ID usuario:", user.id)
            print("Username:", user.username)
            print("ID perfil:", user.user_profile_id)
            print("Cambio obligatorio:", user.must_change_password)

            print(
                "Contraseña válida:",
                verify_password(
                    temporary_password,
                    user.password_hash
                )
            )

            perfil = db.scalar(
                select(UserProfile).where(
                    UserProfile.id == user.user_profile_id
                )
            )

            print("Nombre:", perfil.nombre)
            print("Documento:", perfil.numero_documento)

        finally:
            db.rollback()
            print("ROLLBACK ejecutado")

if __name__ == "__main__":
    probar_creacion_usuario()


