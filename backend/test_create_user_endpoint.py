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
                        "correo": f"{nombre_rol.lower()}@example.com"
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
                            "numero_documento": "99998010",
                            "correo": "sin_auth@example.com"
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
                        "correo": "nuevo_usuario@example.com"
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

                assert perfil_creado.correo == "nuevo_usuario@example.com"
                assert perfil_creado.email_verified is False

                print("OK: perfil guardado en PostgreSQL")
                print("OK: correo almacenado correctamente")
                print("OK: correo inicialmente no verificado")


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
                                ),
                                "correo": f"intento_{nombre_rol.lower()}@example.com"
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
                            "numero_documento": "99998040",
                            "correo": "rol_invalido@example.com"
                        },
                        "role": "SUPERVISOR"
                    }
                )

                assert response.status_code == 422, response.text
                print("OK: rol inválido rechazado")


                # Correo obligatorio omitido
                response = client.post(
                    "/users/",
                    headers={"Authorization": f"Bearer {token_admin}"},
                    json={
                        "profile": {
                            "nombre": "Usuario sin correo",
                            "numero_documento": "99998050"
                        },
                        "role": "MENSAJERO"
                    }
                )

                assert response.status_code == 422, response.text
                print("OK: correo omitido rechazado")


                # Correos inválidos
                correos_invalidos = [
                    ("Correo NULL", None),
                    ("Correo vacío", ""),
                    ("Correo con espacios", "   "),
                    ("Correo con formato inválido", "correo_invalido"),
                    ("Correo demasiado largo", "a" * 250 + "@example.com")
                ]

                for indice, (descripcion, correo) in enumerate(correos_invalidos):
                    response = client.post(
                        "/users/",
                        headers={
                            "Authorization": f"Bearer {token_admin}"
                        },
                        json={
                            "profile": {
                                "nombre": "Usuario correo inválido",
                                "numero_documento": f"9999810{indice}",
                                "correo": correo
                            },
                            "role": "MENSAJERO"
                        }
                    )

                    assert response.status_code == 422, response.text
                    print(f"OK: {descripcion} rechazado")


                # Correos duplicados
                correos_duplicados = [
                    "nuevo_usuario@example.com",
                    "NUEVO_USUARIO@EXAMPLE.COM",
                    "  nuevo_usuario@example.com  "
                ]

                for indice, correo in enumerate(correos_duplicados):
                    response = client.post(
                        "/users/",
                        headers={
                            "Authorization": f"Bearer {token_admin}"
                        },
                        json={
                            "profile": {
                                "nombre": "Usuario correo duplicado",
                                "numero_documento": f"9999820{indice}",
                                "correo": correo
                            },
                            "role": "MENSAJERO"
                        }
                    )

                    assert response.status_code == 409, response.text

                    assert response.json()["detail"] == (
                        "El correo electrónico ya está registrado"
                    )

                    print(f"OK: correo duplicado rechazado: {correo!r}")


                # Normalización del correo electrónico
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json={
                        "profile": {
                            "nombre": "Usuario correo normalizado",
                            "numero_documento": "99998300",
                            "correo": "  CORREO_NORMALIZADO@EXAMPLE.COM  "
                        },
                        "role": "MENSAJERO"
                    }
                )

                assert response.status_code == 201, response.text

                perfil_normalizado = db.scalar(
                    select(UserProfile).where(
                        UserProfile.numero_documento == "99998300"
                    )
                )

                assert perfil_normalizado is not None
                assert perfil_normalizado.correo == (
                    "correo_normalizado@example.com"
                )

                assert perfil_normalizado.email_verified is False
                print("OK: correo normalizado correctamente")


                # Intento de verificar correo desde la solicitud
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    },
                    json={
                        "profile": {
                            "nombre": "Usuario verificación no autorizada",
                            "numero_documento": "99998301",
                            "correo": "verificacion@example.com",
                            "email_verified": True
                        },
                        "role": "MENSAJERO"
                    }
                )

                assert response.status_code == 201, response.text

                perfil_verificacion = db.scalar(
                    select(UserProfile).where(
                        UserProfile.numero_documento == "99998301"
                    )
                )

                assert perfil_verificacion is not None
                assert perfil_verificacion.email_verified is False

                print("OK: verificación no autorizada ignorada")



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


