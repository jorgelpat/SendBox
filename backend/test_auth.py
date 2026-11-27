from sqlalchemy import select

from app.database import SessionLocal
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.services.auth_service import (
    authenticate_user,
    CredencialesInvalidasError,
    UsuarioInactivoError,
)


def probar_autenticacion():

    with SessionLocal() as db:

        try:
            # Obtener un rol existente
            role = db.scalar(select(Role).limit(1))

            if role is None:
                print("No hay roles registrados")
                return

            # Preparar datos del usuario temporal
            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "Usuario prueba auth",
                    "numero_documento": "9999999999",
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            # Crear usuario temporal
            user, temporary_password = create_user(db, datos)

            print("Usuario temporal creado:", user.username)

            # Autenticación correcta
            autenticado = authenticate_user(
                db,
                "9999999999",
                temporary_password
            )

            assert autenticado.id == user.id
            print("OK: autenticación correcta")

            # Contraseña incorrecta
            try:
                authenticate_user(
                    db,
                    "9999999999",
                    "clave_incorrecta"
                )
                raise AssertionError(
                    "Se aceptó una contraseña incorrecta."
                )
            except CredencialesInvalidasError:
                print("OK: contraseña incorrecta rechazada")

            # Documento inexistente
            try:
                authenticate_user(
                    db,
                    "0000000000",
                    temporary_password
                )
                raise AssertionError(
                    "Se aceptó un documento inexistente"
                )
            except CredencialesInvalidasError:
                print("OK: documento inexistente rechazado")

            # Usuario inactivo
            user.active = False
            db.flush()

            try:
                authenticate_user(
                    db,
                    "9999999999",
                    temporary_password
                )
                raise AssertionError(
                    "Se permitió ingresar a un usuario inactivo"
                )
            except UsuarioInactivoError:
                print("OK: usuario inactivo rechazado")


            # Restaurar estado activo
            user.active = True
            db.flush()

            # Verificar cambio obligatorio de contraseña
            autenticado = authenticate_user(
                db,
                "9999999999",
                temporary_password
            )

            assert autenticado.must_change_password is True
            print("OK: cambio obligatorio de contraseña")

            print("Todas las pruebas finalizaron correctamente")

        finally:
            db.rollback()
            print("ROLLBACK ejecutado")


if __name__ == "__main__":
    probar_autenticacion()



