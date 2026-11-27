from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.schemas.user import UserCreate
from app.services.user_service import create_user


def probar_actualizacion_usuarios():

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

            # 1. Crear usuarios de prueba
            for indice, nombre_rol in enumerate(roles):

                documento = f"9999700{indice}"

                datos = UserCreate.model_validate({
                    "profile": {
                        "nombre": f"Prueba {nombre_rol}",
                        "numero_documento": documento,
                        "telefono": "3101234567",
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

            db.commit()

            with TestClient(app) as client:

                # 2. Autenticar usuarios y cambiar contraseñas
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

                    nueva_password = (f"ClaveSegura{nombre_rol}2026!")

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

                    assert response.status_code == 200, response.text

                    datos_usuario["token"] = token
                    datos_usuario["password"] = nueva_password

                print("OK: usuarios de prueba preparados")

                # Preparar variables
                mensajero = usuarios["MENSAJERO"]["user"]

                usuario_id = mensajero.id

                documento_original = mensajero.profile.numero_documento
                nombre_original = mensajero.profile.nombre
                correo_original = mensajero.profile.correo

                token_admin = usuarios["ADMIN"]["token"]

                headers_admin = {
                    "Authorization": f"Bearer {token_admin}"
                }

                url = f"/users/{usuario_id}"


                # Simular un correo previamente verificado
                mensajero.profile.email_verified = True

                db.commit()
                db.refresh(mensajero.profile)

                assert mensajero.profile.email_verified is True
                print("OK: correo previamente verificado simulado")


                # 3. Actualización sin JWT
                response = client.patch(
                    url,
                    json={"telefono": "3001234567"}
                )

                assert response.status_code == 401, response.text

                print("OK: actualización sin JWT rechazada")

                # 4. Actualización parcial
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={"telefono": "3001234567"}
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.telefono == "3001234567"

                print("OK: teléfono actualizado")

                # 5. Verificar campos no modificados
                assert mensajero.profile.nombre == nombre_original
                assert mensajero.profile.numero_documento == documento_original
                assert mensajero.profile.correo == correo_original
                assert mensajero.profile.email_verified is True

                print("OK: verificación del correo permanece intacta")
                print("OK: campos omitidos permanecen intactos")

                # 6. Rechazar eliminación del correo electrónico
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={"correo": None}
                )

                assert response.status_code == 422, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.correo == correo_original
                assert mensajero.profile.email_verified is True

                print("OK: correo NULL rechazado")
                print("OK: correo y verificación permanecen intactos")

                # 7. Validar permisos
                for nombre_rol in ["OPERADOR", "MENSAJERO"]:

                    token = usuarios[nombre_rol]["token"]

                    response = client.patch(
                        url,
                        headers={"Authorization": f"Bearer {token}"},
                        json={"telefono": "1111111111"}
                    )

                    assert response.status_code == 403, response.text

                    print(
                        f"OK: {nombre_rol} no puede actualizar usuarios"
                    )

                # 8. Usuario inexistente
                response = client.patch(
                    "/users/-1",
                    headers=headers_admin,
                    json={"telefono": "3001234567"}
                )

                assert response.status_code == 404, response.text

                print("OK: usuario inexistente devuelve 404")

                # 9. Validar campos obligatorios
                datos_invalidos = [
                    {"nombre": ""},
                    {"nombre": "   "},
                    {"nombre": None},
                    {"numero_documento": None},
                    {"numero_documento": ""}
                ]

                for datos in datos_invalidos:

                    response = client.patch(
                        url,
                        headers=headers_admin,
                        json=datos
                    )

                    assert response.status_code == 400, response.text

                    print(f"OK: datos inválidos rechazados: {datos}")

                # 10. Documento duplicado
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "numero_documento": usuarios["OPERADOR"]["documento"]
                    }
                )

                assert response.status_code == 409, response.text

                print("OK: documento duplicado rechazado")

                # 11. Actualizar con el mismo documento
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "numero_documento": documento_original
                    }
                )

                assert response.status_code == 200, response.text

                print("OK: documento propio permitido")

                # 12. Cambiar número de documento
                documento_nuevo = "99997099"

                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "numero_documento": documento_nuevo
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.numero_documento == documento_nuevo
                assert mensajero.profile.nombre == nombre_original
                assert mensajero.profile.telefono == "3001234567"
                assert mensajero.profile.correo == correo_original
                assert mensajero.profile.email_verified is True

                print("OK: número de documento actualizado")

                # 13. Login con documento anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento_original,
                        "password": usuarios["MENSAJERO"]["password"]
                    }
                )

                assert response.status_code == 401, response.text
                print("OK: documento anterior no permite login")

                # 14. Login con documento nuevo
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento_nuevo,
                        "password": usuarios["MENSAJERO"]["password"]
                    }
                )

                assert response.status_code == 200, response.text
                print("OK: documento nuevo permite login")

                # 15. Validar correos inválidos
                correos_invalidos = [
                    ("Correo vacío", ""),
                    ("Correo con espacios", "   "),
                    ("Correo con formato inválido", "correo_invalido"),
                    ("Correo demasiado largo", "a" * 250 + "@example.com")
                ]

                for descripcion, correo in correos_invalidos:
                    response = client.patch(
                        url,
                        headers=headers_admin,
                        json={"correo": correo}
                    )

                    assert response.status_code == 422, response.text

                    db.refresh(mensajero.profile)

                    assert mensajero.profile.correo == correo_original
                    assert mensajero.profile.email_verified is True

                    print(f"OK: {descripcion} rechazado")

                # 16. Validar correos duplicados
                correo_operador = usuarios["OPERADOR"]["user"].profile.correo

                correos_duplicados = [
                    correo_operador,
                    correo_operador.upper(),
                    f"  {correo_operador.upper()}  "
                ]

                for correo in correos_duplicados:
                    response = client.patch(
                        url,
                        headers=headers_admin,
                        json={"correo": correo}
                    )

                    assert response.status_code == 409, response.text

                    assert response.json()["detail"] == (
                        "El correo electrónico ya está registrado"
                    )

                    db.refresh(mensajero.profile)

                    assert mensajero.profile.correo == correo_original
                    assert mensajero.profile.email_verified is True

                    print(f"OK: correo duplicado rechazado: {correo!r}")

                # 17. Actualizar con el mismo correo
                correos_propios = [
                    correo_original,
                    correo_original.upper(),
                    f"  {correo_original.upper()}  "
                ]

                for correo in correos_propios:
                    response = client.patch(
                        url,
                        headers=headers_admin,
                        json={"correo": correo}
                    )

                    assert response.status_code == 200, response.text

                    db.refresh(mensajero.profile)

                    assert mensajero.profile.correo == correo_original
                    assert mensajero.profile.email_verified is True

                    print(f"OK: correo propio permitido: {correo!r}")

                # 18. Cambiar correo electrónico
                correo_nuevo = "nuevo_mensajero@example.com"

                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "correo": f"  {correo_nuevo.upper()}  "
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.correo == correo_nuevo
                assert mensajero.profile.email_verified is False

                assert mensajero.profile.nombre == nombre_original
                assert mensajero.profile.numero_documento == documento_nuevo
                assert mensajero.profile.telefono == "3001234567"

                print("OK: nuevo correo almacenado y normalizado")
                print("OK: verificación del correo restablecida")
                print("OK: demás campos permanecen intactos")

                # 19. Intentar modificar directamente email_verified
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "email_verified": True
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.correo == correo_nuevo
                assert mensajero.profile.email_verified is False

                print("OK: verificación no autorizada ignorada")

                # 20. Actualizar con el mismo correo no verificado
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={"correo": correo_nuevo}
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero.profile)

                assert mensajero.profile.correo == correo_nuevo
                assert mensajero.profile.email_verified is False

                print("OK: correo no verificado conserva su estado")


            print(
                "Todas las pruebas de actualización "
                "finalizaron correctamente."
            )

        finally:

            app.dependency_overrides.pop(get_db, None)

            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_actualizacion_usuarios()
