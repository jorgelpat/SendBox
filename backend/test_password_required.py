from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role, User
from app.schemas.user import UserCreate
from app.services.user_service import create_user


def probar_cambio_obligatorio():

    with engine.connect() as connection:

        transaction = connection.begin()

        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint",
            expire_on_commit=False
        )

        def override_get_db():
            yield db

        app.dependency_overrides[get_db] = override_get_db

        try:
            # Obtener un rol existente
            role = db.scalar(select(Role).limit(1))

            assert role is not None, "No hay roles registrados."


            # Crear usuario temporal
            documento = "99999999"

            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "Prueba Cambio Obligatorio",
                    "numero_documento": documento,
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            user, temporary_password = create_user(
                db,
                datos
            )

            # Establecer el usuario como punto de partida
            # dentro de la transacción externa.
            db.commit()

            user_id = user.id
            nueva_password = "ClaveNuevaSegura2026!"

            assert user.must_change_password is True

            version_original = user.token_version

            assert version_original == 0

            print("OK: versión inicial del usuario correcta")

            with TestClient(app) as client:

                # Iniciar sesión con contraseña temporal
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, (
                    response.text
                )

                resultado_login = response.json()

                assert (
                    resultado_login["must_change_password"]
                    is True
                )

                token = resultado_login["access_token"]

                headers = {"Authorization": f"Bearer {token}"}

                print("OK: login con contraseña temporal")


                # Intentar acceder a la ruta protegida
                response = client.get(
                    "/auth/test-protected",
                    headers=headers
                )

                assert response.status_code == 403, response.text

                print("OK: acceso bloqueado por contraseña temporal")


                # Cambiar la contraseña
                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": temporary_password,
                        "new_password": nueva_password
                    }
                )

                assert response.status_code == 200, (
                    response.text
                )

                print("OK: contraseña cambiada")


                # Comprobar estado en PostgreSQL
                db.expire_all()

                usuario_actualizado = db.get(
                    User,
                    user_id
                )

                assert usuario_actualizado is not None

                assert (
                    usuario_actualizado.must_change_password
                    is False
                )

                print("OK: cambio obligatorio desactivado")

                assert (
                    usuario_actualizado.token_version
                    == version_original + 1
                )

                print("OK: cambio de contraseña incrementa la versión")
                

                # Intentar acceder con el JWT original
                response = client.get(
                    "/auth/test-protected",
                    headers=headers
                )

                assert response.status_code == 401, (
                    response.text
                )

                print("OK: JWT original revocado después del cambio")


                # Login con contraseña anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": temporary_password
                    }
                )

                assert response.status_code == 401, (
                    response.text
                )

                print("OK: contraseña temporal rechazada")


                # Login con contraseña nueva
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": nueva_password
                    }
                )

                assert response.status_code == 200, (
                    response.text
                )

                resultado_login_nuevo = response.json()

                assert (
                    resultado_login_nuevo["must_change_password"]
                    is False
                )

                assert resultado_login_nuevo["access_token"]

                token_nuevo = resultado_login_nuevo["access_token"]

                headers_nuevo = {
                    "Authorization": f"Bearer {token_nuevo}"
                }

                print("OK: login con contraseña nueva")

                # Acceder a la ruta protegida con el nuevo JWT
                response = client.get(
                    "/auth/test-protected",
                    headers=headers_nuevo
                )

                assert response.status_code == 200, (
                    response.text
                )

                assert (
                    response.json()["user_id"] == user_id
                )

                print("OK: acceso autorizado con el nuevo JWT")

                # Verificar que el nuevo login conserva la versión
                db.refresh(usuario_actualizado)

                assert (
                    usuario_actualizado.token_version
                    == version_original + 1
                )

                assert (
                    usuario_actualizado.must_change_password
                    is False
                )

                print("OK: nuevo login conserva la versión")

                # Verificar que el JWT original sigue revocado
                response = client.get(
                    "/auth/test-protected",
                    headers=headers
                )

                assert response.status_code == 401, (
                    response.text
                )

                print("OK: JWT original permanece revocado")

                print(
                    f"Versión final: "
                    f"{usuario_actualizado.token_version}"
                )

            print(
                "Todas las pruebas del cambio obligatorio "
                "finalizaron correctamente."
            )

        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_cambio_obligatorio()
