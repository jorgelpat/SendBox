from fastapi.testclient import TestClient

from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.core.security import verify_password
from app.schemas.user import UserCreate
from app.services.user_service import create_user


def probar_restablecimiento_contrasenas():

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

            cuentas = {
                "ADMIN": "ADMIN",
                "OPERADOR": "OPERADOR",
                "MENSAJERO": "MENSAJERO",
                "ADMIN_SECUNDARIO": "ADMIN",
                "USUARIO_INACTIVO": "OPERADOR",
                "ADMIN_TEMPORAL": "ADMIN"
            }

            usuarios = {}

            # 1. Crear usuarios de prueba
            for indice, (nombre, rol) in enumerate(cuentas.items()):

                documento = f"9999601{indice}"

                datos = UserCreate.model_validate({
                    "profile": {
                        "nombre": f"Prueba {nombre}",
                        "numero_documento": documento,
                        "telefono": None,
                        "correo": f"reset_{nombre.lower()}@example.com"
                    },
                    "role": rol
                })

                user, password = create_user(db, datos)

                usuarios[nombre] = {
                    "user": user,
                    "documento": documento,
                    "password": password
                }

                assert user.must_change_password is True

                print(f"OK: usuario {nombre} creado")

            db.commit()

            print("OK: usuarios de prueba preparados")

            with TestClient(app) as client:

                # 2. Autenticar todos los usuarios
                for nombre, datos_usuario in usuarios.items():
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

                    datos_usuario["token"] = resultado["access_token"]

                    print(f"OK: login de {nombre}")

                # 3. Cambiar contraseñas temporales
                for nombre, datos_usuario in usuarios.items():

                    if nombre == "ADMIN_TEMPORAL":
                        continue

                    nueva_password = f"ClaveSegura{nombre}2026!"

                    response = client.post(
                        "/auth/change-password",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        },
                        json={
                            "current_password": datos_usuario["password"],
                            "new_password": nueva_password
                        }
                    )

                    assert response.status_code == 200, response.text

                    datos_usuario["password"] = nueva_password

                    db.refresh(datos_usuario["user"])

                    assert datos_usuario["user"].must_change_password is False

                    print(f"OK: contraseña actualizada de {nombre}")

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

                    print(f"OK: nuevo JWT obtenido para {nombre}")

                # 4. Desactivar usuario de prueba
                usuario_inactivo = usuarios["USUARIO_INACTIVO"]["user"]

                usuario_inactivo.active = False

                db.commit()
                db.refresh(usuario_inactivo)

                assert usuario_inactivo.active is False

                print("OK: usuario inactivo preparado")

                # 5. Verificar estados iniciales
                for nombre, datos_usuario in usuarios.items():

                    user = datos_usuario["user"]

                    db.refresh(user)

                    assert user.active == (
                        nombre != "USUARIO_INACTIVO"
                    )

                    assert user.must_change_password == (
                        nombre == "ADMIN_TEMPORAL"
                    )

                    print(f"OK: estado inicial de {nombre} verificado")

                # 6. Preparar variables de prueba
                admin = usuarios["ADMIN"]["user"]
                operador = usuarios["OPERADOR"]["user"]
                mensajero = usuarios["MENSAJERO"]["user"]

                admin_secundario = usuarios["ADMIN_SECUNDARIO"]["user"]
                admin_temporal = usuarios["ADMIN_TEMPORAL"]["user"]

                # Guardar versiones originales de todos los usuarios
                versiones_originales = {
                    nombre: datos_usuario["user"].token_version
                    for nombre, datos_usuario in usuarios.items()
                }

                password_admin = usuarios["ADMIN"]["password"]

                headers_admin = {
                    "Authorization": f"Bearer {usuarios['ADMIN']['token']}"
                }

                url = f"/users/{operador.id}/reset-password"

                datos_reset = {
                    "current_password": password_admin
                }

                print("OK: variables de restablecimiento preparadas")

                # 7. Guardar estado original del usuario objetivo
                db.refresh(operador)

                hash_original_operador = operador.password_hash

                assert operador.active is True
                assert operador.must_change_password is False

                # 8. Restablecimiento sin autenticación
                response = client.post(
                    url,
                    json=datos_reset
                )

                assert response.status_code == 401, response.text

                print("OK: restablecimiento sin JWT rechazado")

                # 9. ADMIN con contraseña temporal
                response = client.post(
                    url,
                    headers={
                        "Authorization": (
                            f"Bearer {usuarios['ADMIN_TEMPORAL']['token']}"
                        )
                    },
                    json={
                        "current_password": usuarios["ADMIN_TEMPORAL"]["password"]
                    }
                )

                assert response.status_code == 403, response.text

                print("OK: ADMIN con contraseña temporal bloqueado")

                # 10. Validar permisos de OPERADOR y MENSAJERO
                for nombre_rol in ["OPERADOR", "MENSAJERO"]:

                    datos_usuario = usuarios[nombre_rol]

                    response = client.post(
                        f"/users/{admin_secundario.id}/reset-password",
                        headers={
                            "Authorization": f"Bearer {datos_usuario['token']}"
                        },
                        json={
                            "current_password": datos_usuario["password"]
                        }
                    )

                    assert response.status_code == 403, response.text

                    print(f"OK: {nombre_rol} no puede restablecer contraseñas")

                # 11. Verificar que no se modificaron las credenciales
                db.refresh(operador)

                assert operador.password_hash == hash_original_operador
                assert operador.must_change_password is False
                assert operador.active is True

                assert verify_password(
                    usuarios["OPERADOR"]["password"],
                    operador.password_hash
                )

                print("OK: credenciales del OPERADOR permanecen intactas")


                db.refresh(admin_secundario)

                assert admin_secundario.must_change_password is False
                assert admin_secundario.active is True

                assert verify_password(
                    usuarios["ADMIN_SECUNDARIO"]["password"],
                    admin_secundario.password_hash
                )

                print("OK: credenciales del ADMIN_SECUNDARIO permanecen intactas")

                # 12. Contraseña del administrador incorrecta
                response = client.post(
                    url,
                    headers=headers_admin,
                    json={
                        "current_password": "ContrasenaIncorrecta2026!"
                    }
                )

                assert response.status_code == 403, response.text

                assert response.json()["detail"] == "La contraseña del administrador es incorrecta"

                print("OK: contraseña incorrecta del ADMIN rechazada")

                # 13. Contraseña del administrador omitida
                response = client.post(
                    url,
                    headers=headers_admin,
                    json={}
                )

                assert response.status_code == 422, response.text

                print("OK: contraseña del ADMIN omitida rechazada")

                # 14. Validar contraseñas inválidas
                contrasenas_invalidas = [
                    ("Contraseña vacía", "", 403),
                    ("Contraseña NULL", None, 422),
                    ("Contraseña con espacios", "   ", 403)
                ]

                for descripcion, password, codigo_esperado in contrasenas_invalidas:
                    response = client.post(
                        url,
                        headers=headers_admin,
                        json={
                            "current_password": password
                        }
                    )

                    assert response.status_code == codigo_esperado, response.text
                    print(f"OK: {descripcion} rechazada")

                # 15. Verificar credenciales después de intentos fallidos
                db.refresh(operador)

                assert operador.password_hash == hash_original_operador
                assert operador.must_change_password is False
                assert operador.active is True
                assert verify_password(
                    usuarios["OPERADOR"]["password"],
                    operador.password_hash
                )

                print("OK: intentos fallidos no modificaron las credenciales")

                # 16. Verificar credenciales del administrador
                db.refresh(admin)

                assert admin.active is True
                assert admin.must_change_password is False
                assert verify_password(
                    password_admin,
                    admin.password_hash
                )

                print("OK: credenciales del ADMIN permanecen intactas")

                # 17. Usuario objetivo inexistente
                response = client.post(
                    "/users/-1/reset-password",
                    headers=headers_admin,
                    json=datos_reset
                )

                assert response.status_code == 404, response.text
                assert response.json()["detail"] == "El usuario no existe"

                print("OK: restablecimiento de usuario inexistente rechazado")

                # 18. Impedir autorrestableciemiento
                db.refresh(admin)

                hash_original_admin = admin.password_hash

                response = client.post(
                    f"/users/{admin.id}/reset-password",
                    headers=headers_admin,
                    json=datos_reset
                )

                assert response.status_code == 409, response.text
                assert response.json()["detail"] == (
                    "No puede restablecer su propia contraseña. "
                    "Debe utilizar la opción de cambiar contraseña."
                )

                print("OK: autorrestablecimiento del ADMIN rechazado")

                # 19. Verificar credenciales después de las restricciones
                db.refresh(admin)

                assert admin.password_hash == hash_original_admin
                assert admin.must_change_password is False
                assert admin.active is True

                assert verify_password(
                    password_admin,
                    admin.password_hash
                )

                db.refresh(operador)

                assert operador.password_hash == hash_original_operador
                assert operador.must_change_password is False
                assert operador.active is True

                print("OK: restricciones no modificaron las credenciales")

                # Verificar versiones después de los intentos fallidos
                for nombre, datos_usuario in usuarios.items():

                    db.refresh(datos_usuario["user"])

                    assert (
                        datos_usuario["user"].token_version
                        == versiones_originales[nombre]
                    ), f"Versión modificada inesperadamente: {nombre}"

                print("OK: intentos fallidos no incrementaron token_version")

                # 20. Guardar información original del operador
                db.refresh(operador)
                db.refresh(operador.profile)

                password_original_operador = usuarios["OPERADOR"]["password"]

                datos_originales_operador = {
                    "username": operador.username,
                    "active": operador.active,
                    "nombre": operador.profile.nombre,
                    "numero_documento": operador.profile.numero_documento,
                    "telefono": operador.profile.telefono,
                    "correo": operador.profile.correo,
                    "email_verified": operador.profile.email_verified,
                    "roles": {rol.name for rol in operador.roles}
                }

                print("OK: información original del OPERADOR guardada")

                # 21. Restablecer contraseña del OPERADOR
                response = client.post(
                    url,
                    headers=headers_admin,
                    json=datos_reset
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_reset = response.json()

                assert resultado_reset["user_id"] == operador.id
                assert resultado_reset["must_change_password"] is True
                assert isinstance(
                    resultado_reset["temporary_password"],
                    str
                )

                assert resultado_reset["temporary_password"]

                password_temporal_operador = resultado_reset["temporary_password"]

                assert password_temporal_operador != password_original_operador

                print("OK: contraseña del OPERADOR restablecida")

                # 22. Verificar seguridad de la respuesta
                assert response.headers.get("Cache-Control") == "no-store"

                assert set(resultado_reset.keys()) == {
                    "user_id",
                    "temporary_password",
                    "must_change_password"
                }

                print("OK: respuesta de restablecimiento validada")

                # 23. Verificar cambios en la base de datos
                db.refresh(operador)

                assert operador.password_hash != hash_original_operador
                assert operador.must_change_password is True
                assert operador.active is True

                # Verificar incremento de versión del operador
                assert (
                    operador.token_version
                    == versiones_originales["OPERADOR"] + 1
                )

                print("OK: token_version del OPERADOR incrementado")

                # Verificar que la versión del administrador no cambió
                db.refresh(admin)

                assert (
                    admin.token_version
                    == versiones_originales["ADMIN"]
                )

                print("OK: token_version del ADMIN permanece intacto")

                print("OK: cambios del restablecimiento guardados en PostgreSQL")

                # 24. Verificar que no se modificaron otros datos
                db.refresh(operador.profile)

                datos_actuales_operador = {
                    "username": operador.username,
                    "active": operador.active,
                    "nombre": operador.profile.nombre,
                    "numero_documento": operador.profile.numero_documento,
                    "telefono": operador.profile.telefono,
                    "correo": operador.profile.correo,
                    "email_verified": operador.profile.email_verified,
                    "roles": {rol.name for rol in operador.roles}
                }

                assert datos_actuales_operador == datos_originales_operador

                print("OK: perfil, roles y estado del OPERADOR permanecen intactos")

                # 25. Verificar el hash de la contraseña temporal
                db.refresh(operador)

                assert operador.password_hash != password_temporal_operador

                assert verify_password(
                    password_temporal_operador,
                    operador.password_hash
                )

                assert not verify_password(
                    password_original_operador,
                    operador.password_hash
                )

                print("OK: hash de la contraseña temporal verificado")
                print("OK: contraseña anterior ya no coincide con el hash")

                # 26. Intentar login con la contraseña anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["OPERADOR"]["documento"],
                        "password": password_original_operador
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: login con contraseña anterior rechazado")

                # 27. Login con la nueva contraseña temporal
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["OPERADOR"]["documento"],
                        "password": password_temporal_operador
                    }
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_login = response.json()

                assert resultado_login["must_change_password"] is True

                assert resultado_login["token_type"] == "bearer"

                assert resultado_login["access_token"]

                token_temporal_operador = resultado_login["access_token"]

                headers_operador_temporal = {
                    "Authorization": f"Bearer {token_temporal_operador}"
                }

                print("OK: login con contraseña temporal exitoso")
                print("OK: cambio obligatorio de contraseña confirmado")

                # 28. Comprobar bloqueo con contraseña temporal
                response = client.get(
                    "/users/",
                    headers=headers_operador_temporal
                )

                assert response.status_code == 403, response.text

                print("OK: funcionalidades bloqueadas con contraseña temporal")

                # 29. Comprobar comportamiento del JWT anterior
                headers_operador_anterior = {
                    "Authorization": f"Bearer {usuarios['OPERADOR']['token']}"
                }

                response = client.get(
                    "/users/",
                    headers=headers_operador_anterior
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior del OPERADOR revocado")

                # Verificar revocación directamente en la autenticación
                response = client.get(
                    "/auth/me",
                    headers=headers_operador_anterior
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior no permite autenticación")

                # 30. Consultar perfil con contraseña temporal
                response = client.get(
                    "/auth/me",
                    headers=headers_operador_temporal
                )

                assert response.status_code == 200, response.text

                assert response.json()["id"] == operador.id

                print("OK: consulta del perfil propio permitida")

                # 31. Cambiar contraseña temporal por definitiva
                password_definitiva_operador = "NuevaClaveOperador2026!"

                response = client.post(
                    "/auth/change-password",
                    headers=headers_operador_temporal,
                    json={
                        "current_password": password_temporal_operador,
                        "new_password": password_definitiva_operador
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(operador)

                assert operador.must_change_password is False

                assert verify_password(
                    password_definitiva_operador,
                    operador.password_hash
                )

                assert not verify_password(
                    password_temporal_operador,
                    operador.password_hash
                )

                print("OK: contraseña definitiva establecida")
                print("OK: obligación de cambiar contraseña eliminada")

                # Verificar segundo incremento de versión
                assert (
                    operador.token_version
                    == versiones_originales["OPERADOR"] + 2
                )

                print("OK: segundo incremento de token_version confirmado")

                # Verificar revocación del JWT temporal
                response = client.get(
                    "/auth/me",
                    headers=headers_operador_temporal
                )

                assert response.status_code == 401, response.text

                print("OK: JWT temporal del OPERADOR revocado")

                # 32. Rechazar login con contraseña temporal utilizada
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["OPERADOR"]["documento"],
                        "password": password_temporal_operador
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: contraseña temporal anterior rechazada")

                # 33. Login con contraseña definitiva
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["OPERADOR"]["documento"],
                        "password": password_definitiva_operador
                    }
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_login = response.json()

                assert resultado_login["must_change_password"] is False
                assert resultado_login["access_token"]

                usuarios["OPERADOR"]["password"] = password_definitiva_operador
                usuarios["OPERADOR"]["token"] = resultado_login["access_token"]

                headers_operador_definitivo = {
                    "Authorization": (
                        f"Bearer {usuarios['OPERADOR']['token']}"
                    )
                }

                print("OK: login con contraseña definitiva exitoso")

                # 34. Comprobar recuperación de funcionalidades
                response = client.get(
                    "/users/",
                    headers=headers_operador_definitivo
                )

                assert response.status_code == 200, response.text

                print("OK: funcionalidades del OPERADOR recuperadas")

                # Verificar que los JWT anteriores permanecen revocados
                tokens_anteriores = {
                    "original": headers_operador_anterior,
                    "temporal": headers_operador_temporal
                }

                for nombre_token, headers_token in tokens_anteriores.items():

                    response = client.get(
                        "/auth/me",
                        headers=headers_token
                    )

                    assert response.status_code == 401, response.text

                    print(
                        f"OK: JWT {nombre_token} del OPERADOR "
                        "permanece revocado"
                    )

                # 35. Verificar estado inicial del usuario inactivo
                db.refresh(usuario_inactivo)

                assert usuario_inactivo.active is False
                assert usuario_inactivo.must_change_password is False

                hash_original_inactivo = usuario_inactivo.password_hash

                password_original_inactivo = usuarios["USUARIO_INACTIVO"]["password"]

                print("OK: estado inicial del usuario inactivo verificado")

                # 36. Restablecer contraseña de usuario inactivo
                response = client.post(
                    f"/users/{usuario_inactivo.id}/reset-password",
                    headers=headers_admin,
                    json=datos_reset
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_reset_inactivo = response.json()

                assert resultado_reset_inactivo["user_id"] == usuario_inactivo.id
                assert resultado_reset_inactivo["must_change_password"] is True

                password_temporal_inactivo = (
                    resultado_reset_inactivo["temporary_password"]
                )

                assert password_temporal_inactivo
                assert password_temporal_inactivo != password_original_inactivo

                print("OK: contraseña del usuario inactivo restablecida")

                # 37. Verificar credenciales y estado del usuario inactivo
                db.refresh(usuario_inactivo)

                assert usuario_inactivo.active is False
                assert usuario_inactivo.must_change_password is True
                assert usuario_inactivo.password_hash != hash_original_inactivo
                assert usuario_inactivo.password_hash != password_temporal_inactivo

                assert verify_password(
                    password_temporal_inactivo,
                    usuario_inactivo.password_hash
                )

                assert not verify_password(
                    password_original_inactivo,
                    usuario_inactivo.password_hash
                )

                print("OK: nuevo hash del usuario inactivo verificado")
                print("OK: la cuenta permanece inactiva")

                assert (
                    usuario_inactivo.token_version
                    == versiones_originales["USUARIO_INACTIVO"] + 1
                )

                print("OK: token_version del usuario inactivo incrementado")

                # 38. Intentar login mientras la cuenta está inactiva
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["USUARIO_INACTIVO"]["documento"],
                        "password": password_temporal_inactivo
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: login del usuario inactivo rechazado")

                # 39. Comprobar bloqueo del JWT anterior
                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": (
                            f"Bearer {usuarios['USUARIO_INACTIVO']['token']}"
                        )
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: JWT del usuario inactivo bloqueado")

                # 40. Reactivar usuario mediante el endpoint de estado
                response = client.patch(
                    f"/users/{usuario_inactivo.id}/status",
                    headers=headers_admin,
                    json={
                        "active": True
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(usuario_inactivo)

                assert usuario_inactivo.active is True
                assert usuario_inactivo.must_change_password is True

                assert verify_password(
                    password_temporal_inactivo,
                    usuario_inactivo.password_hash
                )

                print("OK: usuario reactivado correctamente")
                print("OK: reactivación conserva el cambio obligatorio de contraseña")

                assert (
                    usuario_inactivo.token_version
                    == versiones_originales["USUARIO_INACTIVO"] + 1
                )

                print("OK: reactivación no incrementa token_version")

                response = client.get(
                    "/auth/me",
                    headers={
                        "Authorization": (
                            f"Bearer {usuarios['USUARIO_INACTIVO']['token']}"
                        )
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior permanece revocado tras la reactivación")

                # 41. Login después de reactivar la cuenta
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": usuarios["USUARIO_INACTIVO"]["documento"],
                        "password": password_temporal_inactivo
                    }
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_login_inactivo = response.json()

                assert resultado_login_inactivo["must_change_password"] is True
                assert resultado_login_inactivo["access_token"]

                print("OK: login exitoso después de la reactivación")

                # 42. Comprobar restricción después de la reactivación
                response = client.get(
                    "/users/",
                    headers={
                        "Authorization": (
                            f"Bearer {resultado_login_inactivo['access_token']}"
                        )
                    }
                )

                assert response.status_code == 403, response.text

                print("OK: usuario reactivado debe cambiar su contraseña")

                # 43. Verificar estado inicial del administrador secundario
                db.refresh(admin_secundario)

                assert admin_secundario.active is True
                assert admin_secundario.must_change_password is False

                assert "ADMIN" in {
                    rol.name for rol in admin_secundario.roles
                }

                hash_original_admin_secundario = admin_secundario.password_hash

                password_original_admin_secundario = (
                    usuarios["ADMIN_SECUNDARIO"]["password"]
                )

                print("OK: estado inicial del ADMIN_SECUNDARIO verificado")

                # 44. Restablecer contraseña de otro administrador
                response = client.post(
                    f"/users/{admin_secundario.id}/reset-password",
                    headers=headers_admin,
                    json=datos_reset
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_reset_admin = response.json()

                assert resultado_reset_admin["user_id"] == admin_secundario.id
                assert resultado_reset_admin["must_change_password"] is True

                password_temporal_admin_secundario = (
                    resultado_reset_admin["temporary_password"]
                )

                assert password_temporal_admin_secundario
                assert password_temporal_admin_secundario != password_original_admin_secundario

                print("OK: contraseña del ADMIN_SECUNDARIO restablecida")

                # 45. Verificar credenciales del administrador secundario
                db.refresh(admin_secundario)

                assert admin_secundario.active is True
                assert admin_secundario.must_change_password is True
                assert admin_secundario.password_hash != hash_original_admin_secundario
                assert admin_secundario.password_hash != password_temporal_admin_secundario

                assert verify_password(
                    password_temporal_admin_secundario,
                    admin_secundario.password_hash
                )

                assert not verify_password(
                    password_original_admin_secundario,
                    admin_secundario.password_hash
                )

                assert "ADMIN" in {
                    rol.name for rol in admin_secundario.roles
                }

                print("OK: nuevo hash del ADMIN_SECUNDARIO verificado")
                print("OK: ADMIN_SECUNDARIO conserva su rol y estado activo")

                assert (
                    admin_secundario.token_version
                    == versiones_originales["ADMIN_SECUNDARIO"] + 1
                )

                print("OK: token_version del ADMIN_SECUNDARIO incrementado")

                headers_admin_secundario_anterior = {
                    "Authorization": (
                        f"Bearer {usuarios['ADMIN_SECUNDARIO']['token']}"
                    )
                }

                response = client.get(
                    "/auth/me",
                    headers=headers_admin_secundario_anterior
                )

                assert response.status_code == 401, response.text

                print("OK: JWT anterior del ADMIN_SECUNDARIO revocado")

                # 46. Rechazar login con contraseña anterior
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": (
                            usuarios["ADMIN_SECUNDARIO"]["documento"]
                        ),
                        "password": password_original_admin_secundario
                    }
                )

                assert response.status_code == 401, response.text

                print("OK: contraseña anterior del ADMIN_SECUNDARIO rechazada")

                # 47. Login del administrador secundario
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": (
                            usuarios["ADMIN_SECUNDARIO"]["documento"]
                        ),
                        "password": password_temporal_admin_secundario
                    }
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_login_admin = response.json()

                assert resultado_login_admin["must_change_password"] is True
                assert resultado_login_admin["access_token"]

                headers_admin_secundario_temporal = {
                    "Authorization": (
                        f"Bearer {resultado_login_admin['access_token']}"
                    )
                }

                print("OK: login del ADMIN_SECUNDARIO con contraseña temporal")

                # 48. Comprobar bloqueo de privilegios administrativos
                db.refresh(operador)

                hash_actual_operador = operador.password_hash

                response = client.post(
                    f"/users/{operador.id}/reset-password",
                    headers=headers_admin_secundario_temporal,
                    json={
                        "current_password": password_temporal_admin_secundario
                    }
                )

                assert response.status_code == 403, response.text

                db.refresh(operador)

                assert operador.password_hash == hash_actual_operador
                assert operador.must_change_password is False

                print("OK: privilegios del ADMIN_SECUNDARIO restringidos")
                print("OK: credenciales del OPERADOR permanecen intactas")

                # 49. Cambiar contraseña del administrador secundario
                password_definitiva_admin_secundario = (
                    "NuevaClaveAdminSecundario2026!"
                )

                response = client.post(
                    "/auth/change-password",
                    headers=headers_admin_secundario_temporal,
                    json={
                        "current_password": password_temporal_admin_secundario,
                        "new_password": password_definitiva_admin_secundario
                    }
                )

                assert response.status_code == 200, response.text

                db.refresh(admin_secundario)

                assert admin_secundario.must_change_password is False

                assert verify_password(
                    password_definitiva_admin_secundario,
                    admin_secundario.password_hash
                )

                assert not verify_password(
                    password_temporal_admin_secundario,
                    admin_secundario.password_hash
                )

                print("OK: contraseña definitiva del ADMIN_SECUNDARIO establecida")

                assert (
                    admin_secundario.token_version
                    == versiones_originales["ADMIN_SECUNDARIO"] + 2
                )

                print("OK: segundo incremento de versión del ADMIN_SECUNDARIO")

                response = client.get(
                    "/auth/me",
                    headers=headers_admin_secundario_temporal
                )

                assert response.status_code == 401, response.text

                print("OK: JWT temporal del ADMIN_SECUNDARIO revocado")

                # 50. Login con contraseña definitiva
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": (
                            usuarios["ADMIN_SECUNDARIO"]["documento"]
                        ),
                        "password": password_definitiva_admin_secundario
                    }
                )

                assert response.status_code == 200, (
                    f"HTTP inesperado: {response.status_code}"
                )

                resultado_login_admin = response.json()

                assert resultado_login_admin["must_change_password"] is False

                headers_admin_secundario_definitivo = {
                    "Authorization": (
                        f"Bearer {resultado_login_admin['access_token']}"
                    )
                }

                # Comprobar acceso exclusivo de administradores
                response = client.get(
                    "/auth/test-admin",
                    headers=headers_admin_secundario_definitivo
                )

                assert response.status_code == 200, response.text

                print("OK: privilegios del ADMIN_SECUNDARIO recuperados")

                tokens_anteriores_admin = {
                    "original": headers_admin_secundario_anterior,
                    "temporal": headers_admin_secundario_temporal
                }

                for nombre_token, headers_token in tokens_anteriores_admin.items():

                    response = client.get(
                        "/auth/me",
                        headers=headers_token
                    )

                    assert response.status_code == 401, response.text

                    print(
                        f"OK: JWT {nombre_token} del ADMIN_SECUNDARIO "
                        "permanece revocado"
                    )

                # 51. Verificar administrador principal
                db.refresh(admin)

                assert admin.active is True
                assert admin.must_change_password is False
                assert admin.password_hash == hash_original_admin

                assert verify_password(
                    password_admin,
                    admin.password_hash
                )

                print("OK: credenciales del ADMIN principal permanecen intactas")

                # Verificar que la versión del administrador no cambió
                assert (
                    admin.token_version
                    == versiones_originales["ADMIN"]
                )

                print("OK: versión del ADMIN principal permanece intacta")

                # Verificar que su JWT continúa siendo válido
                response = client.get(
                    "/auth/test-admin",
                    headers=headers_admin
                )

                assert response.status_code == 200, response.text

                print("OK: JWT del ADMIN principal permanece válido")

                print(
                    "\nTodas las pruebas de restablecimiento "
                    "de contraseñas finalizaron correctamente."
                )

        finally:

            app.dependency_overrides.pop(get_db, None)

            db.close()
            transaction.rollback()

            print("ROLLBACK externo ejecutado.")


if __name__ == "__main__":
    probar_restablecimiento_contrasenas()


