from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.security import verify_password



def probar_cambio_password():

    """ 
    Una conexión y una transacción externa.
    Los commits del endpoint quedarán contenidos
    dentro de esta transacción de prueba.
    """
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
            role = db.scalar(select(Role).limit(1))

            assert role is not None, ("No hay roles registrados")

            documento = "99999999"

            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "Usuario Prueba Password",
                    "numero_documento": documento,
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            user, temporary_password = create_user(db, datos)

            db.commit()

            user_id = user.id
            version_original = user.token_version
            nuevo_password = "NuevaClaveSegura2026!"

            with TestClient(app) as client:

                #Iniciar sesión
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, (response.text)

                token = response.json()["access_token"]

                headers = {"Authorization": f"Bearer {token}"}


                # Contraseña actual incorrecta
                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": "Incorrecta12345!",
                        "new_password": nuevo_password
                    }
                )

                assert response.status_code == 400, (response.text)

                print("OK: contraseña actual incorrecta")


                # Contraseña nueva reutilizada
                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": temporary_password,
                        "new_password": temporary_password
                    }
                )

                assert response.status_code == 400, response.text

                print("OK: contraseña reutilizada rechazada")

                # Contraseña demasiado corta
                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": temporary_password,
                        "new_password": "123"
                    }
                )

                assert response.status_code == 422, (response.text)

                print("OK: contraseña corta rechazada")

                # Verificar versión después de intentos fallidos
                db.refresh(user)

                assert user.token_version == version_original

                print("OK: intentos fallidos no incrementan token_version")

                # Cambio correcto
                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": temporary_password,
                        "new_password": nuevo_password
                    }
                )

                assert response.status_code == 200, (response.text)

                print("OK: contraseña actualizada")

                # Verificar datos persistidos
                db.expire_all()

                usuario_actualizado = db.get(
                    type(user),
                    user_id
                )

                assert usuario_actualizado is not None
                assert usuario_actualizado.must_change_password is False
                assert verify_password(
                    nuevo_password,
                    usuario_actualizado.password_hash
                )

                print("OK: hash y estado actualizados")

                # Verificar incremento de versión
                assert usuario_actualizado.token_version == version_original + 1

                print("OK: token_version incrementado correctamente")

                # Verificar revocación del JWT anterior
                response = client.get(
                    "/auth/me",
                    headers=headers
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior revocado")

                # Login con contraseña anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": temporary_password
                    }
                )

                assert response.status_code == 401, (response.text)

                print("OK: contraseña anterior rechazada")

                # Login con contraseña nueva
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento,
                        "password": nuevo_password
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["must_change_password"] is False

                print("OK: login con contraseña nueva")

                # Verificar autenticación con el nuevo JWT
                nuevo_token = response.json()["access_token"]

                nuevos_headers = {
                    "Authorization": f"Bearer {nuevo_token}"
                }

                response = client.get(
                    "/auth/me",
                    headers=nuevos_headers
                )

                assert response.status_code == 200, response.text

                print("OK: nuevo JWT permite autenticación")


                # Verificar que el JWT anterior permanece revocado
                response = client.get(
                    "/auth/me",
                    headers=headers
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior permanece revocado")

            print("Todas las pruebas finalizaron correctamente")

        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()

            # Revierte incluso los cambios confirmados
            # mediante db.commit() dentro del endpoint.
            transaction.rollback()

            print("ROLLBACK externo ejecutado")


if __name__ == "__main__":
    probar_cambio_password()







