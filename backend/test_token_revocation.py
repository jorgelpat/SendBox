from datetime import datetime, timedelta, timezone
from time import sleep

import jwt

from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.jwt import (
    SECRET_KEY,
    ALGORITHM,
    create_access_token
)


def generar_token_prueba(user_id, token_version, incluir_version=True):

    ahora = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": ahora,
        "exp": ahora + timedelta(minutes=30),
        "type": "access"
    }

    if incluir_version:
        payload["token_version"] = token_version

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def probar_revocacion_tokens():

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

            # 1. PREPARACIÓN Y AUTENTICACIÓN

            print("\nBLOQUE 1. PREPARACIÓN Y AUTENTICACIÓN")

            roles = ["OPERADOR", "MENSAJERO"]

            usuarios = {}

            for indice, nombre_rol in enumerate(roles):

                # Comprobar que el rol existe
                role = db.scalar(
                    select(Role).where(
                        Role.name == nombre_rol
                    )
                )

                assert role is not None, (
                    f"No existe el rol {nombre_rol}"
                )

                documento = f"9999600{indice}"

                datos = UserCreate.model_validate({
                    "profile": {
                        "nombre": f"Prueba revocación {nombre_rol}",
                        "numero_documento": documento,
                        "telefono": None,
                        "correo": (
                            f"revocacion_{nombre_rol.lower()}@example.com"
                        )
                    },
                    "role": nombre_rol
                })

                user, temporary_password = create_user(
                    db,
                    datos
                )

                usuarios[nombre_rol] = {
                    "user": user,
                    "documento": documento,
                    "password": temporary_password
                }

                assert user.token_version == 0
                assert user.must_change_password is True
                assert user.active is True

                print(f"OK: usuario {nombre_rol} creado con versión 0")


            # Confirmar el SAVEPOINT inicial
            db.commit()

            with TestClient(app) as client:

                for nombre_rol, datos_usuario in usuarios.items():

                    # Login con contraseña temporal
                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": datos_usuario["documento"],
                            "password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 200, response.text

                    resultado = response.json()

                    assert resultado["must_change_password"] is True

                    token_temporal = resultado["access_token"]

                    datos_usuario["token_temporal"] = token_temporal

                    print(f"OK: login temporal de {nombre_rol}")


                    # Definir contraseña definitiva
                    nueva_password = (
                        f"ClaveSegura{nombre_rol}2026!"
                    )

                    # Cambiar contraseña temporal
                    response = client.post(
                        "/auth/change-password",
                        headers={
                            "Authorization": f"Bearer {token_temporal}"
                        },
                        json={
                            "current_password": datos_usuario["password"],
                            "new_password": nueva_password
                        }
                    )

                    assert response.status_code == 200, response.text

                    datos_usuario["password"] = nueva_password

                    db.refresh(datos_usuario["user"])

                    assert datos_usuario["user"].token_version == 1
                    assert datos_usuario["user"].must_change_password is False

                    print(f"OK: contraseña de {nombre_rol} actualizada")
                    print(f"OK: versión de {nombre_rol} incrementada a 1")


                    # Comprobar revocación del JWT temporal
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token_temporal}"
                        }
                    )

                    assert response.status_code == 401, response.text

                    print(f"OK: JWT temporal de {nombre_rol} revocado")


                    # Login con contraseña definitiva
                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": datos_usuario["documento"],
                            "password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 200, response.text

                    resultado = response.json()

                    assert resultado["must_change_password"] is False

                    datos_usuario["token"] = resultado["access_token"]

                    print(f"OK: login definitivo de {nombre_rol}")


                    # Comprobar el nuevo JWT
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token']}"
                            )
                        }
                    )

                    assert response.status_code == 200, response.text

                    assert (
                        response.json()["id"]
                        == datos_usuario["user"].id
                    )

                    db.refresh(datos_usuario["user"])

                    assert datos_usuario["user"].token_version == 1

                    print(f"OK: JWT vigente de {nombre_rol} aceptado")

                # Establecer usuarios de referencia
                principal = usuarios["OPERADOR"]
                secundario = usuarios["MENSAJERO"]

                version_principal = principal["user"].token_version
                version_secundario = secundario["user"].token_version

                assert version_principal == 1
                assert version_secundario == 1

                print("\nESTADO INICIAL DE LAS PRUEBAS")

                print(f"Usuario principal: {principal['user'].id}")
                print(f"Versión principal: {version_principal}")

                print(f"Usuario secundario: {secundario['user'].id}")
                print(f"Versión secundaria: {version_secundario}")

                print("\nBLOQUE 1 FINALIZADO CORRECTAMENTE")

                # 2. VERSIONES INVÁLIDAS

                print("\nBLOQUE 2. VERSIONES INVÁLIDAS")

                token_control = generar_token_prueba(
                    user_id=principal["user"].id,
                    token_version=version_principal
                )

                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {token_control}"
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["id"] == principal["user"].id

                print("OK: JWT generado manualmente aceptado")

                casos_invalidos = [
                    ("Campo ausente", None, False),
                    ("Versión negativa", -1, True),
                    ("Versión de texto", "1", True),
                    ("Versión decimal", 1.0, True),
                    ("Versión booleana True", True, True),
                    ("Versión booleana False", False, True),
                    ("Versión nula", None, True),
                    ("Versión de tipo lista", [], True),
                    ("Versión de tipo diccionario", {}, True)
                ]

                for descripcion, valor, incluir_version in casos_invalidos:

                    token_invalido = generar_token_prueba(
                        user_id=principal["user"].id,
                        token_version=valor,
                        incluir_version=incluir_version
                    )

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token_invalido}"
                        }
                    )

                    assert response.status_code == 401, (
                        f"{descripcion}: "
                        f"se esperaba HTTP 401, "
                        f"se obtuvo HTTP {response.status_code}. "
                        f"Respuesta: {response.text}"
                    )

                    assert response.headers.get(
                        "WWW-Authenticate"
                    ) == "Bearer"

                    print(f"OK: {descripcion} rechazada (401)")

                # Verificar que las versiones no cambiaron
                db.refresh(principal["user"])
                db.refresh(secundario["user"])

                assert principal["user"].token_version == version_principal
                assert secundario["user"].token_version == version_secundario

                print("OK: versiones de los usuarios sin modificaciones")


                # Verificar que los JWT legítimos siguen funcionando
                for datos_usuario in (principal, secundario):

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token']}"
                            )
                        }
                    )

                    assert response.status_code == 200, response.text
                    assert response.json()["id"] == datos_usuario["user"].id

                print("OK: JWT legítimos continúan vigentes")
                print("\nBLOQUE 2 FINALIZADO CORRECTAMENTE")


                # 3. VERSIONES INCONSISTENTES

                print("\nBLOQUE 3. VERSIONES INCONSISTENTES")

                casos_version = [
                    ("Versión anterior", version_principal - 1, 401),
                    ("Versión vigente", version_principal, 200),
                    ("Versión superior", version_principal + 1, 401),
                    ("Versión muy superior", version_principal + 998, 401)
                ]

                for descripcion, version, estado_esperado in casos_version:

                    token_prueba = create_access_token(
                        user_id=principal["user"].id,
                        token_version=version
                    )

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token_prueba}"
                        }
                    )

                    assert response.status_code == estado_esperado, (
                        f"{descripcion}: "
                        f"se esperaba HTTP {estado_esperado}, "
                        f"se obtuvo HTTP {response.status_code}. "
                        f"Respuesta: {response.text}"
                    )

                    if estado_esperado == 200:

                        assert response.json()["id"] == principal["user"].id

                    else:

                        assert response.headers.get(
                            "WWW-Authenticate"
                        ) == "Bearer"

                    print(
                        f"OK: {descripcion} "
                        f"(token_version={version}) "
                        f"HTTP {response.status_code}"
                    )

                # Verificar que las versiones permanecen intactas
                db.refresh(principal["user"])
                db.refresh(secundario["user"])

                assert principal["user"].token_version == version_principal

                assert secundario["user"].token_version == version_secundario

                assert principal["user"].active is True
                assert secundario["user"].active is True

                assert principal["user"].must_change_password is False
                assert secundario["user"].must_change_password is False

                print("OK: estado de los usuarios sin modificaciones")


                # Comprobar que los JWT originales siguen vigentes
                for datos_usuario in (principal, secundario):

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token']}"
                            )
                        }
                    )

                    assert response.status_code == 200, response.text
                    assert response.json()["id"] == datos_usuario["user"].id

                print("OK: JWT legítimos continúan vigentes")
                print("\nBLOQUE 3 FINALIZADO CORRECTAMENTE")


                # BLOQUE 4. REVOCACIÓN DE MÚLTIPLES SESIONES

                print("\nBLOQUE 4. REVOCACIÓN DE MÚLTIPLES SESIONES")

                dispositivos = [
                    "Computador",
                    "Celular",
                    "Tablet"
                ]

                sesiones = {}

                for dispositivo in dispositivos:

                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": principal["documento"],
                            "password": principal["password"]
                        }
                    )

                    assert response.status_code == 200, response.text

                    resultado = response.json()

                    assert resultado["must_change_password"] is False

                    sesiones[dispositivo] = resultado["access_token"]

                    print(f"OK: inicio de sesión desde {dispositivo}")

                    sleep(1.1)


                # Comprobar que los tres JWT son diferentes
                assert len(set(sesiones.values())) == 3

                print("OK: tres JWT diferentes generados")

                # Comprobar las sesiones antes de la revocación
                for dispositivo, token in sesiones.items():

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    assert response.json()["id"] == principal["user"].id

                    print(f"OK: sesión de {dispositivo} vigente (200)")


                # Comprobar que iniciar sesión no incrementa la versión
                db.refresh(principal["user"])

                assert principal["user"].token_version == version_principal

                print("OK: múltiples inicios de sesión no modifican la versión")

                # Guardar las condiciones anteriores al cambio
                version_antes_cambio = principal["user"].token_version

                password_anterior = principal["password"]

                password_nueva = "NuevaClaveRevocacion2026!"


                # Cambiar contraseña desde el computador
                response = client.post(
                    "/auth/change-password",
                    headers={
                        "Authorization": (
                            f"Bearer {sesiones['Computador']}"
                        )
                    },
                    json={
                        "current_password": password_anterior,
                        "new_password": password_nueva
                    }
                )

                assert response.status_code == 200, response.text

                principal["password"] = password_nueva

                print("OK: cambio voluntario de contraseña realizado")


                # Verificar el incremento de versión
                db.refresh(principal["user"])

                assert (
                    principal["user"].token_version
                    == version_antes_cambio + 1
                )

                assert principal["user"].must_change_password is False

                assert principal["user"].active is True

                print(
                    f"OK: versión incrementada de "
                    f"{version_antes_cambio} a "
                    f"{principal['user'].token_version}"
                )

                # Comprobar que todas las sesiones fueron revocadas
                for dispositivo, token in sesiones.items():

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token}"
                        }
                    )

                    assert response.status_code == 401, (
                        f"La sesión de {dispositivo} "
                        f"debería estar revocada. "
                        f"Respuesta: {response.text}"
                    )

                    assert response.headers.get(
                        "WWW-Authenticate"
                    ) == "Bearer"

                    print(f"OK: sesión de {dispositivo} revocada (401)")

                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {principal['token']}"
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: JWT original del usuario principal revocado")


                # Comprobar que la versión permanece estable
                db.refresh(principal["user"])

                assert (
                    principal["user"].token_version
                    == version_antes_cambio + 1
                )

                print("OK: versión estable después de rechazar los JWT")

                print("\nBLOQUE 4 FINALIZADO CORRECTAMENTE")


                # BLOQUE 5. AISLAMIENTO Y RECUPERACIÓN

                print("\nBLOQUE 5. AISLAMIENTO Y RECUPERACIÓN")

                # Intentar iniciar sesión con la contraseña anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": principal["documento"],
                        "password": password_anterior
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: contraseña anterior rechazada (401)")

                # Iniciar sesión con la nueva contraseña
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": principal["documento"],
                        "password": principal["password"]
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["must_change_password"] is False

                token_nuevo = resultado["access_token"]

                print("OK: login con nueva contraseña (200)")


                # Comprobar la versión contenida en el nuevo JWT
                payload = jwt.decode(
                    token_nuevo,
                    SECRET_KEY,
                    algorithms=[ALGORITHM]
                )

                assert payload["token_version"] == version_antes_cambio + 1
                assert payload["sub"] == str(principal["user"].id)
                assert payload["type"] == "access"

                print("OK: nuevo JWT generado con versión 2")

                # Verificar el acceso con el nuevo JWT
                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {token_nuevo}"
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["id"] == principal["user"].id

                print("OK: nuevo JWT permite recuperar el acceso (200)")


                # Verificar acceso a una ruta protegida por rol
                response = client.get(
                    "/auth/test-operator",
                    headers={
                        "Authorization": f"Bearer {token_nuevo}"
                    }
                )

                assert response.status_code == 200, response.text

                print("OK: permisos del OPERADOR conservados (200)")

                # Verificar que el usuario secundario no fue afectado
                db.refresh(secundario["user"])

                assert secundario["user"].token_version == version_secundario
                assert secundario["user"].active is True
                assert secundario["user"].must_change_password is False

                print("OK: estado del MENSAJERO sin modificaciones")


                # Utilizar el JWT original del MENSAJERO
                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": f"Bearer {secundario['token']}"
                    }
                )

                assert response.status_code == 200, response.text
                assert response.json()["id"] == secundario["user"].id

                print("OK: JWT original del MENSAJERO continúa vigente (200)")


                # Comprobar que conserva sus permisos
                response = client.get(
                    "/auth/test-courier",
                    headers={
                        "Authorization": f"Bearer {secundario['token']}"
                    }
                )

                assert response.status_code == 200, response.text

                print("OK: permisos del MENSAJERO conservados (200)")

                # Reunir todos los JWT anteriores del usuario principal
                tokens_revocados = {
                    "JWT temporal": principal["token_temporal"],
                    "JWT original": principal["token"],
                    "JWT de control": token_control,
                    **sesiones
                }


                # Comprobar que permanecen revocados
                for descripcion, token in tokens_revocados.items():

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token}"
                        }
                    )

                    assert response.status_code == 401, (
                        f"{descripcion} no debería recuperar su validez. "
                        f"Respuesta: {response.text}"
                    )

                    assert response.headers.get(
                        "WWW-Authenticate"
                    ) == "Bearer"

                    print(f"OK: {descripcion} permanece revocado (401)")

                # Verificar el estado final de ambos usuarios
                db.refresh(principal["user"])
                db.refresh(secundario["user"])

                assert principal["user"].token_version == 2
                assert secundario["user"].token_version == 1

                assert principal["user"].active is True
                assert secundario["user"].active is True

                assert principal["user"].must_change_password is False
                assert secundario["user"].must_change_password is False


                # Verificar nuevamente los JWT vigentes
                tokens_vigentes = [
                    (principal["user"].id, token_nuevo),
                    (secundario["user"].id, secundario["token"])
                ]

                for user_id, token in tokens_vigentes:

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    assert response.json()["id"] == user_id


                print("OK: ambos usuarios conservan acceso autorizado")

                print("\nESTADO FINAL DE LAS PRUEBAS")

                for nombre_rol, datos_usuario in usuarios.items():

                    user = datos_usuario["user"]

                    print(
                        f"{nombre_rol}: "
                        f"token_version={user.token_version}, "
                        f"active={user.active}, "
                        f"must_change_password={user.must_change_password}"
                    )

                print("\nBLOQUE 5 FINALIZADO CORRECTAMENTE")

                print("\nTODAS LAS PRUEBAS DE REVOCACIÓN JWT SUPERADAS")

        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_revocacion_tokens()