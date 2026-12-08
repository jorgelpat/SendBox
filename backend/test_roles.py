
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role
from app.schemas.user import UserCreate
from app.services.user_service import create_user


def probar_roles():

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

            # Comprobar que los tres roles existen
            for nombre_rol in roles:
                role = db.scalar(
                    select(Role).where(
                        Role.name == nombre_rol
                    )
                )

                assert role is not None, (
                    f"No existe el rol {nombre_rol}"
                )

            # Crear un usuario temporal por rol
            usuarios = {}

            for indice, nombre_rol in enumerate(roles):

                documento = f"9999900{indice}"

                datos = UserCreate.model_validate({
                    "profile": {
                        "nombre": f"Prueba {nombre_rol}",
                        "numero_documento": documento,
                        "telefono": None,
                        "correo": f"{nombre_rol.lower()}@example.com"
                    },
                    "role": nombre_rol
                })

                user, password = create_user(
                    db,
                    datos
                )

                usuarios[nombre_rol] = {
                    "user": user,
                    "documento": documento,
                    "password": password
                }

            # Confirmar los SAVEPOINT de creación
            # sin confirmar la transacción externa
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

                # 1. Verificar acceso sin JWT
                response = client.get(
                    "/auth/test-admin"
                )

                assert response.status_code == 401
                print("OK: acceso sin JWT rechazado")

                # 2. Verificar cambio obligatorio
                admin = usuarios["ADMIN"]

                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": admin["documento"],
                        "password": admin["password"]
                    }
                )

                assert response.status_code == 200, (
                    response.text
                )

                token_admin = response.json()["access_token"]

                response = client.get(
                    "/auth/test-admin",
                    headers={
                        "Authorization": f"Bearer {token_admin}"
                    }
                )

                assert response.status_code == 403, (
                    response.text
                )

                print(
                    "OK: contraseña temporal bloquea acceso"
                )

                # 3. Cambiar contraseña de los tres usuarios
                for nombre_rol in roles:

                    datos_usuario = usuarios[nombre_rol]

                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": datos_usuario["documento"],
                            "password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 200, (
                        response.text
                    )

                    token = response.json()["access_token"]

                    nueva_password = (
                        f"ClaveSegura{nombre_rol}2026!"
                    )

                    response = client.post(
                        "/auth/change-password",
                        headers={
                            "Authorization": f"Bearer {token}"
                        },
                        json={
                            "current_password": datos_usuario["password"],
                            "new_password": nueva_password
                        }
                    )

                    assert response.status_code == 200, (
                        response.text
                    )

                    # Conservar el JWT original para comprobar su revocación
                    datos_usuario["token_original"] = token

                    # Actualizar la contraseña almacenada
                    datos_usuario["password"] = nueva_password

                    # Verificar incremento de la versión
                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol] + 1
                    )

                    assert (
                        datos_usuario["user"].must_change_password
                        is False
                    )

                    # Verificar que el JWT original fue revocado
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {token}"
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

                    resultado = response.json()

                    assert resultado["must_change_password"] is False
                    assert resultado["access_token"]

                    # Almacenar el nuevo JWT
                    datos_usuario["token"] = resultado["access_token"]

                    # Verificar que el nuevo JWT funciona
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    assert response.json()["id"] == datos_usuario["user"].id

                    print(f"OK: {nombre_rol} autenticado con nuevo JWT")

                print(
                    "OK: contraseñas actualizadas"
                )

                # 4. Matriz de permisos esperados
                matriz_permisos = {
                    "ADMIN": {
                        "/auth/test-admin": 200,
                        "/auth/test-operator": 200,
                        "/auth/test-courier": 403
                    },
                    "OPERADOR": {
                        "/auth/test-admin": 403,
                        "/auth/test-operator": 200,
                        "/auth/test-courier": 403
                    },
                    "MENSAJERO": {
                        "/auth/test-admin": 403,
                        "/auth/test-operator": 403,
                        "/auth/test-courier": 200
                    }
                }

                # 5. Ejecutar las nueve combinaciones
                for nombre_rol, rutas in matriz_permisos.items():

                    token = usuarios[nombre_rol]["token"]

                    headers = {
                        "Authorization": f"Bearer {token}"
                    }

                    for ruta, codigo_esperado in rutas.items():

                        response = client.get(
                            ruta,
                            headers=headers
                        )

                        assert (
                            response.status_code
                            == codigo_esperado
                        ), (
                            f"Rol: {nombre_rol}, "
                            f"Ruta: {ruta}, "
                            f"Esperado: {codigo_esperado}, "
                            f"Obtenido: {response.status_code}, "
                            f"Respuesta: {response.text}"
                        )

                        print(
                            f"OK: {nombre_rol} -> "
                            f"{ruta} = {response.status_code}"
                        )

                # Probar permisos del endpoint real /users/
                permisos_users = {
                    "ADMIN": 200,
                    "OPERADOR": 200,
                    "MENSAJERO": 403
                }

                for nombre_rol, codigo_esperado in permisos_users.items():

                    token = usuarios[nombre_rol]["token"]

                    response = client.get(
                        "/users/",
                        headers={
                            "Authorization": f"Bearer {token}"
                        }
                    )

                    assert response.status_code == codigo_esperado, (
                        f"Rol: {nombre_rol}, "
                        f"Esperado: {codigo_esperado}, "
                        f"Obtenido: {response.status_code}, "
                        f"Respuesta: {response.text}"
                    )

                    print(
                        f"OK: {nombre_rol} -> /users/ "
                        f"= {response.status_code}"
                    )



                # --------Pruebas de consulta individual de usuarios--------

                usuario_id = usuarios["MENSAJERO"]["user"].id

                # 1. Consulta sin autenticación
                response = client.get(f"/users/{usuario_id}")

                assert response.status_code == 401, response.text
                print("OK: consulta individual sin JWT rechazada")

                # 2. Validar permisos por rol
                permisos_detalle = {
                    "ADMIN": 200,
                    "OPERADOR": 200,
                    "MENSAJERO": 403
                }

                for nombre_rol, codigo_esperado in permisos_detalle.items():
                    token = usuarios[nombre_rol]["token"]

                    response = client.get(
                        f"/users/{usuario_id}",
                        headers={"Authorization": f"Bearer {token}"}
                    )

                    assert response.status_code == codigo_esperado, (
                        f"Rol: {nombre_rol}, "
                        f"Esperado: {codigo_esperado}, "
                        f"Obtenido: {response.status_code}, "
                        f"Respuesta: {response.text}"
                    )

                    if codigo_esperado == 200:
                        resultado = response.json()

                        assert resultado["id"] == usuario_id
                        assert "password_hash" not in resultado

                    print(
                        f"OK: {nombre_rol} -> consulta individual "
                        f"= {response.status_code}"
                    )

                # 3. Usuario inexistente
                token_admin = usuarios["ADMIN"]["token"]

                response = client.get(
                    "/users/-1",
                    headers={"Authorization": f"Bearer {token_admin}"}
                )

                assert response.status_code == 404, response.text
                print("OK: usuario inexistente devuelve 404")

                # 4. ID inválido
                response = client.get(
                    "/users/abc",
                    headers={"Authorization": f"Bearer {token_admin}"}
                )

                assert response.status_code == 422, response.text
                print("OK: ID inválido devuelve 422")

                # Verificación final de versiones y sesiones
                for nombre_rol, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol] + 1
                    )

                    # Verificar que el JWT original sigue revocado
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": (
                                f"Bearer {datos_usuario['token_original']}"
                            )
                        }
                    )

                    assert response.status_code == 401, response.text

                    # Verificar que el JWT actual sigue vigente
                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    print(f"OK: {nombre_rol} conserva su versión y sesión")

                print("\nVERSIONES FINALES")

                for nombre_rol, datos_usuario in usuarios.items():

                    print(
                        f"{nombre_rol}: "
                        f"{datos_usuario['user'].token_version}"
                    )


            print(
                "Todas las pruebas de roles "
                "finalizaron correctamente."
            )

        finally:
            app.dependency_overrides.pop(get_db, None)
            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_roles()




