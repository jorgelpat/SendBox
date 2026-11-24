from fastapi.testclient import TestClient

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role, UserProfile
from app.schemas.user import UserCreate
from app.services.user_service import create_user

def probar_creacion_usuarios():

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
            roles = ["ADMIN", "OPERADOR", "MENSAJERO"]
            usuarios = {}

            # Comprobar roles y crear cuentas de prueba
            for indice, nombre_rol in enumerate(roles):
                role = db.scalar(
                    select(Role).where(
                        Role.name == nombre_rol
                    )
                )
                assert role is not None, (
                    f"No existe el rol {nombre_rol}"
                )

                documento = f"9999800{indice}"

                datos = UserCreate.model_validate({
                    "profile": {
                        "nombre": f"Prueba {nombre_rol}",
                        "numero_documento": documento,
                        "telefono": None,
                        "correo": None
                    },
                    "role": nombre_rol
                })

                user, password = create_user(db, datos)

                usuarios[nombre_rol] = {
                    "user": user,
                    "documento": documento,
                    "password": password
                }

            # Confirmar el SAVEPOINT inicial.
            # La transacción externa sigue abierta.
            db.commit()


            with TestClient(app) as client:

                # Sin autenticación
                response = client.post(
                    "/users/",
                    json={
                        "profile": {
                            "nombre": "Sin autenticación",
                            "numero_documento": "99998010"
                        },
                        "role": "MENSAJERO"
                    }
                )

                assert response.status_code == 401, response.text
                print("OK: creación sin JWT rechazada")


                # Login de los 3 usuarios
                for nombre_rol in roles:
                    datos_usuario = usuarios[nombre_rol]

                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": datos_usuario["documento"],
                            "password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 200, response.text

                    token = response.json()["access_token"]
                    usuarios[nombre_rol]["token"] = token


                # Admin con contraseña temporal
                token_admin = usuarios["ADMIN"]["token"]

                datos_nuevo = {
                    "profile": {
                        "nombre": "Usuario Creado API",
                        "numero_documento": "99998020",
                        "telefono": None,
                        "correo": None
                    },
                    "role": "MENSAJERO"
                }

                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json=datos_nuevo
                )

                assert response.status_code == 403, response.text
                print("OK: contraseña temporal bloquea creación")


                # Cambiar contrasñea de los 3 usuarios
                for nombre_rol in roles:
                    datos_usuario = usuarios[nombre_rol]

                    nueva_password = (
                        f"ClaveSegura{nombre_rol}2026!"
                    )

                    response = client.post(
                        "/auth/change-password",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token']}"
                            )
                        },
                        json={
                            "current_password": datos_usuario["password"],
                            "new_password": nueva_password
                        }
                    )

                    assert response.status_code == 200, response.text

                print("OK: contraseñas de prueba actualizadas")


                # Admin crea usuario
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json=datos_nuevo
                )

                assert response.status_code == 201, response.text

                resultado = response.json()

                assert "user" in resultado
                assert "temporary_password" in resultado
                assert "password_hash" not in resultado["user"]

                temporary_password = resultado["temporary_password"]

                assert isinstance(temporary_password, str)
                assert len(temporary_password) > 0

                print("OK: ADMIN creó usuario correctamente")


                # Verificar persistencia en la transaccion
                perfil_creado = db.scalar(
                    select(UserProfile).where(
                        UserProfile.numero_documento == "99998020"
                    )
                )

                assert perfil_creado is not None
                assert perfil_creado.user.must_change_password is True
                print("OK: perfil guardado en PostgreSQL")


                # Comprobar login del usuario
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "99998020",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["must_change_password"] is True

                print("OK: contraseña temporal permite login")


                # Documento duplicado
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json=datos_nuevo
                )

                assert response.status_code == 409, response.text
                print("OK: documento duplicado rechazado")


                # OPERADOR y MENSAJERO sin permisos
                for nombre_rol in ["OPERADOR", "MENSAJERO"]:
                    response = client.post(
                        "/users/",
                        headers={
                            "Authorization": (
                                f"Bearer {usuarios[nombre_rol]['token']}"
                            )
                        },
                        json={
                            "profile": {
                                "nombre": f"Intento {nombre_rol}",
                                "numero_documento": (
                                    "99998030"
                                    if nombre_rol == "OPERADOR"
                                    else "99998031"
                                )
                            },
                            "role": "MENSAJERO"
                        }
                    )

                    assert response.status_code == 403, response.text
                    print(f"OK: {nombre_rol} no puede crear usuarios")


                # Rol inválido
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json={
                        "profile": {
                            "nombre": "Rol inválido",
                            "numero_documento": "99998040"
                        },
                        "role": "SUPERVISOR"
                    }
                )

                assert response.status_code == 422, response.text
                print("OK: rol inválido rechazado")


            print(
                "Todas las pruebas de creación "
                "finalizaron correctamente."
            )

        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_creacion_usuarios()


