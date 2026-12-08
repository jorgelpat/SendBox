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

            # Registrar las versiones iniciales
            versiones_originales = {}

            for nombre_rol, datos_usuario in usuarios.items():

                db.refresh(datos_usuario["user"])

                versiones_originales[nombre_rol] = (
                    datos_usuario["user"].token_version
                )

                assert versiones_originales[nombre_rol] == 0

            print("OK: versiones iniciales correctas")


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


                # Cambiar contraseña de los 3 usuarios
                for nombre_rol in roles:

                    datos_usuario = usuarios[nombre_rol]

                    # Conservar el JWT original
                    datos_usuario["token_original"] = datos_usuario["token"]

                    nueva_password = (
                        f"ClaveSegura{nombre_rol}2026!"
                    )

                    response = client.post(
                        "/auth/change-password",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token_original']}"
                            )
                        },
                        json={
                            "current_password": datos_usuario["password"],
                            "new_password": nueva_password
                        }
                    )

                    assert response.status_code == 200, response.text

                    # Actualizar la contraseña almacenada
                    datos_usuario["password"] = nueva_password

                    # Comprobar la nueva versión
                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol] + 1
                    )

                    assert (
                        datos_usuario["user"].must_change_password
                        is False
                    )

                    # Comprobar revocación del JWT original
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token_original']}"
                            )
                        }
                    )

                    assert response.status_code == 401, response.text

                    print(f"OK: JWT original de {nombre_rol} revocado")

                    # Iniciar sesión con la contraseña definitiva
                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": datos_usuario["documento"],
                            "password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 200, response.text

                    resultado_login = response.json()

                    assert resultado_login["must_change_password"] is False
                    assert resultado_login["access_token"]

                    # Almacenar el nuevo JWT
                    datos_usuario["token"] = resultado_login["access_token"]

                    print(f"OK: nuevo JWT de {nombre_rol} obtenido")

                print("OK: contraseñas de prueba actualizadas")

                # Actualizar el JWT utilizado por el administrador
                token_admin = usuarios["ADMIN"]["token"]

                print("OK: JWT del administrador actualizado")

                # Intentar crear un usuario con el JWT revocado
                response = client.post(
                    "/users/",
                    headers={
                        "Authorization": (
                            f"Bearer {usuarios['ADMIN']['token_original']}"
                        )
                    },
                    json=datos_nuevo
                )

                assert response.status_code == 401, response.text

                print("OK: JWT revocado del ADMIN no permite crear usuarios")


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
                assert perfil_creado.user.token_version == 0

                print("OK: usuario creado con versión inicial 0")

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

                # Conservar el JWT del usuario creado
                token_usuario_creado = response.json()["access_token"]

                # Comprobar que iniciar sesión no incrementa la versión
                db.refresh(perfil_creado.user)

                assert perfil_creado.user.token_version == 0

                print("OK: primer login conserva la versión inicial")

                # Comprobar que el JWT obtenido es válido
                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {token_usuario_creado}"
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["id"] == perfil_creado.user.id

                print("OK: JWT del usuario creado es válido")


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

                # Verificar versiones de los usuarios de prueba
                for nombre_rol, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol] + 1
                    )

                    # Comprobar que el JWT original sigue revocado
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token_original']}"
                            )
                        }
                    )

                    assert response.status_code == 401, response.text

                    # Comprobar que el JWT actual sigue vigente
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    print(f"OK: {nombre_rol} conserva su versión y sesión")


                # Verificar versiones de los usuarios creados por API
                perfiles_creados = [
                    perfil_creado,
                    perfil_normalizado,
                    perfil_verificacion
                ]

                for perfil in perfiles_creados:

                    db.refresh(perfil.user)

                    assert perfil.user.token_version == 0
                    assert perfil.user.must_change_password is True

                print("OK: usuarios creados por API conservan versión 0")


                # Comprobar que el JWT del nuevo usuario sigue vigente
                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {token_usuario_creado}"
                    }
                )

                assert response.status_code == 200, response.text

                print("OK: JWT del nuevo usuario permanece vigente")


                # Mostrar versiones finales
                print("\nVERSIONES FINALES")

                for nombre_rol, datos_usuario in usuarios.items():

                    print(
                        f"{nombre_rol}: "
                        f"{datos_usuario['user'].token_version}"
                    )

                for perfil in perfiles_creados:

                    print(
                        f"{perfil.nombre}: "
                        f"{perfil.user.token_version}"
                    )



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


