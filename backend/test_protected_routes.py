from datetime import datetime, timedelta, timezone

import jwt
from fastapi.testclient import TestClient
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.jwt import SECRET_KEY, ALGORITHM, create_access_token


def probar_rutas_protegidas():

    with engine.connect() as connection:

        transaction = connection.begin()

        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint",
            expire_on_commit=False,
        )

        def override_get_db():
            yield db

        app.dependency_overrides[get_db] = override_get_db

        try:

            # Verificar la base de datos de pruebas
            database = db.scalar(
                text("SELECT current_database()")
            )

            if database != "sendbox_test":
                raise RuntimeError(
                    "Prueba cancelada: base de datos incorrecta"
                )

            print(f"Base de datos verificada: {database}")

            # Obtener un rol existente
            role = db.scalar(select(Role).limit(1))

            assert role is not None, ("No hay roles registrados")

            # Crear usuario temporal
            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "Usuario prueba jwt",
                    "numero_documento": "99999999",
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            user, temporary_password = create_user(db, datos)

            # Confirmar los datos dentro del savepoint
            db.commit()

            with TestClient(app) as client:

                # solicitud sin token
                response = client.get("/auth/me")

                assert response.status_code == 401
                print("OK: solicitud sin token rechazada")


                # iniciar sesión
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "99999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, response.text

                token = response.json()["access_token"]

                headers = { "Authorization": f"Bearer {token}" }


                # Token válido
                response = client.get(
                    "/auth/me",
                    headers=headers
                )

                assert response.status_code == 200, response.text
                assert response.json()["id"] == user.id

                print("OK: token válido aceptado")


                # Token alterado
                header, payload, signature = token.split(".")

                firma_alterada = (
                    "A" if signature[0] != "A" else "B"
                ) + signature[1:]

                token_alterado = f"{header}.{payload}.{firma_alterada}"

                response = client.get(
                    "/auth/me",
                    headers={"Authorization": f"Bearer {token_alterado}"}
                )

                assert response.status_code == 401
                print("OK: token alterado rechazado")


                # Token expirado
                ahora = datetime.now(timezone.utc)

                token_expirado = jwt.encode(
                    {
                        "sub": str(user.id),
                        "type": "access",
                        "iat": ahora - timedelta(hours=2),
                        "exp": ahora - timedelta(hours=1),
                        "token_version": user.token_version
                    },
                    SECRET_KEY,
                    algorithm=ALGORITHM
                )

                response = client.get(
                    "/auth/me",
                    headers={"Authorization": f"Bearer {token_expirado}"}
                )

                assert response.status_code == 401
                print("OK: token expirado rechazado")


                # usuario desactivado
                user.active = False
                db.flush()
                db.commit()

                response = client.get(
                    "/auth/me",
                    headers=headers
                )

                assert response.status_code == 401
                print("OK: usuario desactivado rechazado")

                user.active = True
                db.flush()
                db.commit()


                # usuario inexistente
                token_inexistente = create_access_token(
                    user_id=999999999999999,
                    token_version=0
                )

                response = client.get(
                    "/auth/me",
                    headers={"Authorization": f"Bearer {token_inexistente}"}
                )

                assert response.status_code == 401
                print("OK: usuario inexistente rechazado")

                # token con tipo incorrecto
                token_tipo_incorrecto = jwt.encode(
                    {
                        "sub": str(user.id),
                        "type": "refresh",
                        "iat": ahora,
                        "exp": ahora + timedelta(minutes=30),
                        "token_version": user.token_version
                    },
                    SECRET_KEY,
                    algorithm=ALGORITHM
                )

                response = client.get(
                    "/auth/me",
                    headers={"Authorization": f"Bearer {token_tipo_incorrecto}"}
                )

                assert response.status_code == 401
                print("OK: tipo de token incorrecto rechazado")

            print(
                "Todas las pruebas de rutas protegidas "
                "finalizaron correctamente."
            )

        finally:
            # Restaurar la dependencia original
            app.dependency_overrides.pop(get_db, None)

            # Cerrar la sesión y revertir la transacción externa
            db.close()
            transaction.rollback()

            print("ROLLBACK ejecutado.")


if __name__ == "__main__":
    probar_rutas_protegidas()



