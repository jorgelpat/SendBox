import jwt

from fastapi.testclient import TestClient
from sqlalchemy import select

from app.main import app
from app.database import SessionLocal
from app.dependencies import get_db
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.jwt import SECRET_KEY, ALGORITHM



def probar_login():
    with SessionLocal() as db:
        # Sustituimos la dependencia de fastapi para que use nuestra sesión de prueba
        def override_get_db():
            yield db

        app.dependency_overrides[get_db] = override_get_db

        try:
            # Buscarun rol existente
            role = db.scalar(select(Role).limit(1))

            assert role is not None, (
                "No hay roles registrados"
            )

            # Crear usuario temporal
            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "usuario prueba login",
                    "numero_documento": "9999999999",
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            user, temporary_password = create_user(db, datos)

            with TestClient(app) as client:

                # Login correcto
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, (response.text)

                resultado = response.json()

                assert resultado["token_type"] == "bearer"
                assert resultado["must_change_password"] is True

                print("OK: login correcto")

                # Validar token JWT
                payload = jwt.decode(
                    resultado["access_token"],
                    SECRET_KEY,
                    algorithms=[ALGORITHM]
                )

                assert payload["sub"] == str(user.id)
                assert payload["type"] == "access"

                print("OK: token JWT válido")

                # Contraseña incorrecta
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": "clave_incorrecta"
                    }
                )

                assert response.status_code == 401

                print("OK: contraseña incorrecta rechazada")

                # Documento inexistente
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "0000000000",
                        "password": temporary_password
                    }
                ) 

                assert response.status_code == 401

                print("OK: documento inexistente rechazado")

                # Usuario inactivo
                user.active = False
                db.flush()

                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 401

                print("OK: usuario inactivo rechazado")

            print("Todas las pruebas HTTP finalizaron correctamente.")

        finally:
            # Limpiar la configuracion de prueba
            app.dependency_overrides.pop(get_db, None)

            # Revertir usuario, perfil y rol asociado
            db.rollback()

            print("ROLLBACK ejecutado")


if __name__ == "__main__":
    probar_login()



