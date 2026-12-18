from sqlalchemy import select, update

from unittest.mock import patch

from app.core.security import verify_password
from app.database import SessionLocal
from app.models import Role, User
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
                raise AssertionError("No hay roles registrados")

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

            # Conservar la versión original del usuario
            user_id = user.id
            version_original = user.token_version
            version_simulada = version_original + 1

            # Simular un cambio de versión después de
            # verificar correctamente la contraseña
            def verificar_y_modificar_version(
                plain_password,
                hashed_password
            ):

                resultado = verify_password(
                    plain_password,
                    hashed_password
                )

                assert resultado is True

                db.execute(
                    update(User)
                    .where(User.id == user_id)
                    .values(token_version=version_simulada)
                    .execution_options(synchronize_session=False)
                )

                return resultado

            with patch(
                "app.services.auth_service.verify_password",
                side_effect=verificar_y_modificar_version
            ) as mock_verificar:

                try:
                    authenticate_user(
                        db,
                        "9999999999",
                        temporary_password
                    )

                except CredencialesInvalidasError:
                    print("OK: cambio de versión durante autenticación rechazado")

                else:
                    raise AssertionError(
                        "Se autenticó un usuario cuya versión cambió"
                    )

            mock_verificar.assert_called_once()

            assert user.token_version == version_simulada

            print("OK: versión del usuario recuperada correctamente")

            print("Todas las pruebas finalizaron correctamente")

        finally:
            db.rollback()
            print("ROLLBACK ejecutado")


if __name__ == "__main__":
    probar_autenticacion()



