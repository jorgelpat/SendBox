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

                    # Guardar la contraseña definitiva
                    datos_usuario["password"] = nueva_password

                    # Iniciar sesión nuevamente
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

                    # Guardar el nuevo JWT
                    datos_usuario["token"] = resultado["access_token"]

                    print(f"OK: {nombre_rol} autenticado con contraseña definitiva")

                print("OK: usuarios de prueba preparados")

                # Registrar versiones originales de los usuarios
                versiones_originales = {}

                for nombre_rol, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    versiones_originales[nombre_rol] = (
                        datos_usuario["user"].token_version
                    )

                    assert versiones_originales[nombre_rol] == 1

                print("OK: versiones originales registradas")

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

                token_mensajero = usuarios["MENSAJERO"]["token"]

                headers_mensajero = {
                    "Authorization": f"Bearer {token_mensajero}"
                }

                url = f"/users/{usuario_id}"


                # Simular un correo previamente verificado
                mensajero.profile.email_verified = True

                db.commit()
                db.refresh(mensajero.profile)

                assert mensajero.profile.email_verified is True
                print("OK: correo previamente verificado simulado")

                # Verificar que los JWT iniciales son válidos
                for nombre_rol, datos_usuario in usuarios.items():

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    print(f"OK: JWT inicial de {nombre_rol} válido")


                # 3. Actualización sin JWT
                response = client.patch(
                    url,
                    json={"telefono": "3001234567"}
                )

                assert response.status_code == 401, response.text

                print("OK: actualización sin JWT rechazada")

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"]
                )

                print("OK: solicitud sin JWT conserva la versión")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"]
                )

                # Verificar que el JWT continúa siendo válido
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero
                )

                assert response.status_code == 200, response.text

                print("OK: cambio de teléfono conserva la sesión")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"]
                )

                print("OK: correo NULL rechazado conserva la versión")

                # 7. Validar permisos
                for nombre_rol in ["OPERADOR", "MENSAJERO"]:

                    token = usuarios[nombre_rol]["token"]

                    response = client.patch(
                        url,
                        headers={"Authorization": f"Bearer {token}"},
                        json={"telefono": "1111111111"}
                    )

                    assert response.status_code == 403, response.text

                    db.refresh(mensajero)

                    assert (
                        mensajero.token_version
                        == versiones_originales["MENSAJERO"]
                    )

                    print(
                        f"OK: {nombre_rol} no puede actualizar usuarios"
                    )

                print("OK: solicitudes sin permisos conservan la versión")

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

                    db.refresh(mensajero)

                    assert (
                        mensajero.token_version
                        == versiones_originales["MENSAJERO"]
                    )

                    print(f"OK: datos inválidos rechazados: {datos}")

                print("OK: datos inválidos conservan la versión")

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

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"]
                )

                assert (
                    mensajero.profile.numero_documento
                    == documento_original
                )

                print("OK: documento duplicado conserva la versión")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"]
                )

                print("OK: mismo documento conserva la versión")

                # Verificar que el JWT original continúa vigente
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero
                )

                assert response.status_code == 200, response.text

                print("OK: JWT original del mensajero permanece válido")

                # Verificar las versiones de todos los usuarios
                for nombre_rol, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol]
                    )

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                print("OK: todos los usuarios conservan sus sesiones")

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

                # Verificar incremento de la versión
                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 1
                )

                print("OK: cambio de documento incrementa la versión")

                # Verificar que el JWT original fue revocado
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero
                )

                assert response.status_code == 401, response.text

                print("OK: cambio de documento revoca el JWT original")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 1
                )

                print("OK: intento de login fallido conserva la versión")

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

                # Obtener el nuevo JWT del mensajero
                resultado = response.json()

                assert resultado["must_change_password"] is False
                assert resultado["access_token"]

                token_mensajero_nuevo_documento = (
                    resultado["access_token"]
                )

                headers_mensajero_nuevo_documento = {
                    "Authorization": f"Bearer {token_mensajero_nuevo_documento}"
                }

                # Verificar que iniciar sesión no incrementa la versión
                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 1
                )

                print("OK: nuevo inicio de sesión conserva la versión")

                # Verificar que el nuevo JWT funciona
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_documento
                )

                assert response.status_code == 200, response.text

                print("OK: JWT obtenido con el nuevo documento válido")

                # Verificar que el JWT anterior permanece revocado
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero
                )

                assert response.status_code == 401, response.text

                print("OK: JWT original permanece revocado")

                # Verificar sesiones de los demás usuarios
                for nombre_rol in ("ADMIN", "OPERADOR"):

                    datos_usuario = usuarios[nombre_rol]

                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre_rol]
                    )

                    response = client.get(
                        "/auth/me",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        }
                    )

                    assert response.status_code == 200, response.text

                    print(f"OK: {nombre_rol} conserva su versión y sesión")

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

                    db.refresh(mensajero)

                    assert (
                        mensajero.token_version
                        == versiones_originales["MENSAJERO"] + 1
                    )

                    print(f"OK: {descripcion} rechazado")

                print("OK: correos inválidos conservan la versión")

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

                    db.refresh(mensajero)

                    assert (
                        mensajero.token_version
                        == versiones_originales["MENSAJERO"] + 1
                    )

                    print(f"OK: correo duplicado rechazado: {correo!r}")

                print("OK: correos duplicados conservan la versión")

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

                    db.refresh(mensajero)

                    assert (
                        mensajero.token_version
                        == versiones_originales["MENSAJERO"] + 1
                    )

                    print(f"OK: correo propio permitido: {correo!r}")

                print("OK: mismo correo normalizado conserva la versión")

                # Verificar que el JWT continúa vigente
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_documento
                )

                assert response.status_code == 200, response.text

                print("OK: actualizaciones de correo sin cambios conservan la sesión")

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

                # Verificar incremento de la versión
                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                print("OK: cambio de correo incrementa la versión")

                # Verificar que ambos JWT anteriores están revocados
                for headers_anteriores in (
                    headers_mensajero,
                    headers_mensajero_nuevo_documento
                ):

                    response = client.get(
                        "/auth/me",
                        headers=headers_anteriores
                    )

                    assert response.status_code == 401, response.text

                print("OK: ambos JWT anteriores permanecen revocados")

                # Iniciar sesión después del cambio de correo
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento_nuevo,
                        "password": usuarios["MENSAJERO"]["password"]
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["must_change_password"] is False
                assert resultado["access_token"]

                token_mensajero_nuevo_correo = (
                    resultado["access_token"]
                )

                headers_mensajero_nuevo_correo = {
                    "Authorization": f"Bearer {token_mensajero_nuevo_correo}"
                }

                # Verificar que el nuevo JWT funciona
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_correo
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                print("OK: nuevo JWT obtenido después del cambio de correo")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                print("OK: modificación no autorizada conserva la versión")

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

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                # Verificar que el tercer JWT continúa vigente
                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_correo
                )

                assert response.status_code == 200, response.text

                print("OK: mismo correo no verificado conserva la sesión")

                # Verificar que los JWT anteriores siguen revocados
                for headers_anteriores in (
                    headers_mensajero,
                    headers_mensajero_nuevo_documento
                ):

                    response = client.get(
                        "/auth/me",
                        headers=headers_anteriores
                    )

                    assert response.status_code == 401, response.text

                print("OK: JWT de versiones anteriores siguen revocados")

                # 21. Cambiar nombre sin revocar sesiones
                nombre_nuevo = "Mensajero Actualizado"

                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={"nombre": nombre_nuevo}
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert mensajero.profile.nombre == nombre_nuevo

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_correo
                )

                assert response.status_code == 200, response.text

                print("OK: cambio de nombre conserva la versión y sesión")

                # 22. Actualización vacía
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={}
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert mensajero.profile.nombre == nombre_nuevo
                assert mensajero.profile.numero_documento == documento_nuevo
                assert mensajero.profile.correo == correo_nuevo
                assert mensajero.profile.telefono == "3001234567"
                assert mensajero.profile.email_verified is False

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 2
                )

                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_nuevo_correo
                )

                assert response.status_code == 200, response.text

                print("OK: actualización vacía conserva datos y sesión")

                # 23. Cambiar documento y correo simultáneamente

                # Simular verificación del correo actual
                mensajero.profile.email_verified = True

                db.commit()
                db.refresh(mensajero.profile)

                assert mensajero.profile.email_verified is True

                documento_final = "99997098"
                correo_final = "mensajero_final@example.com"

                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "numero_documento": documento_final,
                        "correo": correo_final
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert mensajero.profile.numero_documento == documento_final
                assert mensajero.profile.correo == correo_final
                assert mensajero.profile.email_verified is False
                assert mensajero.profile.nombre == nombre_nuevo

                # La versión debe aumentar una sola vez
                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 3
                )

                print("OK: documento y correo actualizados simultáneamente")
                print("OK: modificación simultánea incrementa una sola versión")

                # Verificar todas las generaciones anteriores
                for headers_anteriores in (
                    headers_mensajero,
                    headers_mensajero_nuevo_documento,
                    headers_mensajero_nuevo_correo
                ):

                    response = client.get(
                        "/auth/me",
                        headers=headers_anteriores
                    )

                    assert response.status_code == 401, response.text

                print("OK: las tres generaciones anteriores están revocadas")

                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": documento_final,
                        "password": usuarios["MENSAJERO"]["password"]
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["must_change_password"] is False
                assert resultado["access_token"]

                headers_mensajero_final = {
                    "Authorization": f"Bearer {resultado['access_token']}"
                }

                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_final
                )

                assert response.status_code == 200, response.text

                db.refresh(mensajero)

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 3
                )

                print("OK: cuarto JWT del mensajero válido")

                # 24. Actualización parcialmente inválida
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={
                        "numero_documento": "99997097",
                        "correo": correo_operador
                    }
                )

                assert response.status_code == 409, response.text

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert mensajero.profile.numero_documento == documento_final
                assert mensajero.profile.correo == correo_final
                assert mensajero.profile.email_verified is False

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 3
                )

                response = client.get(
                    "/auth/me",
                    headers=headers_mensajero_final
                )

                assert response.status_code == 200, response.text

                print("OK: actualización parcialmente inválida rechazada")
                print("OK: datos, versión y sesión permanecen intactos")

                # 25. Administrador modifica su propio perfil

                admin = usuarios["ADMIN"]["user"]

                url_admin = f"/users/{admin.id}"

                correo_admin_nuevo = "admin_actualizado@example.com"

                # Simular correo previamente verificado
                admin.profile.email_verified = True

                db.commit()
                db.refresh(admin.profile)

                assert admin.profile.email_verified is True

                # Actualizar el propio correo
                response = client.patch(
                    url_admin,
                    headers=headers_admin,
                    json={"correo": correo_admin_nuevo}
                )

                assert response.status_code == 200, response.text

                db.refresh(admin)
                db.refresh(admin.profile)

                assert admin.profile.correo == correo_admin_nuevo
                assert admin.profile.email_verified is False

                assert (
                    admin.token_version
                    == versiones_originales["ADMIN"] + 1
                )

                print("OK: administrador actualiza su propio correo")
                print("OK: modificación incrementa su propia versión")

                # Verificar que su JWT anterior fue revocado
                response = client.get(
                    "/auth/me",
                    headers=headers_admin
                )

                assert response.status_code == 401, response.text

                print("OK: administrador pierde su sesión anterior")

                # Intentar realizar otra operación administrativa
                response = client.patch(
                    url,
                    headers=headers_admin,
                    json={"telefono": "3119999999"}
                )

                assert response.status_code == 401, response.text

                db.refresh(mensajero)
                db.refresh(mensajero.profile)

                assert mensajero.profile.telefono == "3001234567"

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 3
                )

                print("OK: JWT revocado no permite operaciones administrativas")

                # Iniciar sesión nuevamente como administrador
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["ADMIN"]["documento"],
                        "password": usuarios["ADMIN"]["password"]
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["must_change_password"] is False
                assert resultado["access_token"]

                headers_admin_nuevo = {
                    "Authorization": f"Bearer {resultado['access_token']}"
                }

                # Verificar autenticación
                response = client.get(
                    "/auth/me",
                    headers=headers_admin_nuevo
                )

                assert response.status_code == 200, response.text

                # Verificar permisos administrativos
                response = client.get(
                    "/auth/test-admin",
                    headers=headers_admin_nuevo
                )

                assert response.status_code == 200, response.text

                print("OK: administrador obtiene un nuevo JWT")
                print("OK: administrador conserva sus permisos")

                # 26. Verificación final del versionamiento

                operador = usuarios["OPERADOR"]["user"]

                db.refresh(admin)
                db.refresh(operador)
                db.refresh(mensajero)

                assert (
                    admin.token_version
                    == versiones_originales["ADMIN"] + 1
                )

                assert (
                    operador.token_version
                    == versiones_originales["OPERADOR"]
                )

                assert (
                    mensajero.token_version
                    == versiones_originales["MENSAJERO"] + 3
                )

                assert admin.active is True
                assert operador.active is True
                assert mensajero.active is True

                print("OK: versiones finales correctas")
                print("OK: todas las cuentas permanecen activas")

                # Verificar JWT revocados
                jwt_revocados = {
                    "ADMIN original": headers_admin,
                    "MENSAJERO original": headers_mensajero,
                    "MENSAJERO segundo": headers_mensajero_nuevo_documento,
                    "MENSAJERO tercero": headers_mensajero_nuevo_correo
                }

                for descripcion, headers in jwt_revocados.items():

                    response = client.get(
                        "/auth/me",
                        headers=headers
                    )

                    assert response.status_code == 401, response.text

                    print(f"OK: JWT revocado de {descripcion}")

                # Verificar JWT vigentes
                jwt_vigentes = {
                    "ADMIN": headers_admin_nuevo,
                    "OPERADOR": {
                        "Authorization": f"Bearer {usuarios['OPERADOR']['token']}"
                    },
                    "MENSAJERO": headers_mensajero_final
                }

                for descripcion, headers in jwt_vigentes.items():

                    response = client.get(
                        "/auth/me",
                        headers=headers
                    )

                    assert response.status_code == 200, response.text

                    print(f"OK: JWT vigente de {descripcion}")

                print("\nVERSIONES FINALES")

                for nombre_rol, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    print(
                        f"{nombre_rol}: "
                        f"{datos_usuario['user'].token_version}"
                    )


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
