from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.database import engine
from app.dependencies import get_db
from app.main import app

from app.models import (
    User,
    Courier,
    Client,
    Shipment,
    ShipmentStatusHistory,
    Assignment,
)

from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.services.assignment_service import count_active_shipments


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

        # 1. CREAR USUARIOS TEMPORALES
        usuarios = {}

        for i, nombre_rol in enumerate(
            ["ADMIN", "OPERADOR", "MENSAJERO"]
        ):

            documento = str(99996000 + i)

            data = UserCreate(
                profile={
                    "nombre": f"Prueba {nombre_rol}",
                    "numero_documento": documento,
                    "telefono": "3101234567",
                    "correo": f"{documento}@example.com"
                },
                role=nombre_rol
            )

            user, temporary_password = create_user(db, data)

            usuarios[nombre_rol] = {
                "user": user,
                "documento": documento,
                "temporary_password": temporary_password,
                "password": f"ClaveSegura{nombre_rol}2026!"
            }

        admin = usuarios["ADMIN"]["user"]
        operador = usuarios["OPERADOR"]["user"]
        mensajero = usuarios["MENSAJERO"]["user"]

        # 2. CREAR REGISTRO DE MENSAJERO
        courier = Courier(
            user_id=mensajero.id,
            active=True
        )

        db.add(courier)
        db.flush()

        # 3. CREAR CLIENTE TEMPORAL
        cliente = Client(
            nombre="Cliente de prueba"
        )

        db.add(cliente)
        db.flush()

        # 4. CREAR DOMICILIO TEMPORAL
        shipment = Shipment(
            client_id=cliente.id,
            origen_nombre="Remitente de prueba",
            origen_direccion="Calle 10 # 20-30",
            origen_telefono="3101234567",
            destino_nombre="Destinatario de prueba",
            destino_direccion="Calle 50 # 60-70",
            destino_telefono="3201234567",
            created_by=operador.id
        )

        db.add(shipment)
        db.flush()

        # 5. REGISTRAR ESTADO INICIAL
        db.add(
            ShipmentStatusHistory(
                shipment_id=shipment.id,
                status="CREADO",
                changed_by=operador.id
            )
        )

        db.flush()

        # Confirmar el SAVEPOINT inicial.
        # La transacción externa sigue abierta.

        db.commit()

        print("Datos temporales creados correctamente")

        with TestClient(app) as client:

            # 6. AUTENTICAR LOS USUARIOS
            for nombre_rol, datos in usuarios.items():

                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": datos["documento"],
                        "password": datos["temporary_password"]
                    }
                )

                assert response.status_code == 200, response.text

                token = response.json()["access_token"]

                headers = {
                    "Authorization": f"Bearer {token}"
                }

                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": datos["temporary_password"],
                        "new_password": datos["password"]
                    }
                )

                assert response.status_code == 200, response.text

                # Iniciar sesión nuevamente
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": datos["documento"],
                        "password": datos["password"]
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["must_change_password"] is False
                assert resultado["access_token"]

                # Guardar los encabezados con el nuevo JWT
                datos["headers"] = {
                    "Authorization": f"Bearer {resultado['access_token']}"
                }

                print(f"OK - Nuevo JWT obtenido para {nombre_rol}")

            admin_headers = usuarios["ADMIN"]["headers"]
            operador_headers = usuarios["OPERADOR"]["headers"]
            mensajero_headers = usuarios["MENSAJERO"]["headers"]

            print("Usuarios autenticados correctamente")

            # Guardar las versiones originales de los usuarios
            versiones_originales = {}

            for nombre_rol, datos in usuarios.items():

                db.refresh(datos["user"])

                versiones_originales[nombre_rol] = (
                    datos["user"].token_version
                )

                assert versiones_originales[nombre_rol] == 1

            print("OK - Versiones originales registradas")

            # 7. PRUEBAS DE SEGURIDAD Y VALIDACIÓN
            response = client.patch(
                f"/users/{operador.id}/status",
                json={"active": False}
            )

            assert response.status_code == 401, response.text

            print("OK - Solicitud sin JWT")

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=operador_headers,
                json={"active": False}
            )

            assert response.status_code == 403, response.text

            print("OK - Operador sin permisos")

            response = client.patch(
                f"/users/{operador.id}/status",
                headers=mensajero_headers,
                json={"active": False}
            )

            assert response.status_code == 403, response.text

            print("OK - Mensajero sin permisos")

            response = client.patch(
                "/users/-1/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 404, response.text

            print("OK - Usuario inexistente")

            response = client.patch(
                f"/users/{admin.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 409, response.text

            db.refresh(admin)

            assert admin.active is True

            print("OK - Autodesactivación bloqueada")

            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={}
            )

            assert response.status_code == 422, response.text

            print("OK - Campo active obligatorio")

            # Verificar que las solicitudes rechazadas
            # no modificaron las versiones
            for nombre_rol, datos in usuarios.items():

                db.refresh(datos["user"])

                assert (
                    datos["user"].token_version
                    == versiones_originales[nombre_rol]
                )

            print("OK - Solicitudes rechazadas conservan las versiones")

            # 8. DESACTIVAR OPERADOR
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is False

            assert (
                operador.token_version
                == versiones_originales["OPERADOR"] + 1
            )

            print("OK - Versión del operador incrementada en 1")

            print("OK - Operador desactivado")

            # Intentar iniciar sesión nuevamente.

            response = client.post(
                "/auth/login",
                json={
                    "numero_documento": usuarios["OPERADOR"]["documento"],
                    "password": usuarios["OPERADOR"]["password"]
                }
            )

            assert response.status_code == 401, response.text

            print("OK - Login de operador inactivo bloqueado")

            # Intentar utilizar el JWT anterior.

            response = client.get(
                "/auth/me",
                headers=operador_headers
            )

            assert response.status_code == 401, response.text

            print("OK - JWT de operador inactivo bloqueado")

            # Intentar desactivar una cuenta que ya está inactiva
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is False

            assert (
                operador.token_version
                == versiones_originales["OPERADOR"] + 1
            )

            print("OK - Desactivación repetida conserva la versión")

            # 9. REACTIVAR OPERADOR
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is True

            assert (
                operador.token_version
                == versiones_originales["OPERADOR"] + 1
            )

            print("OK - Reactivación conserva la versión")

            print("OK - Operador reactivado")

            # Intentar utilizar el JWT anterior a la desactivación
            response = client.get(
                "/auth/me",
                headers=operador_headers
            )

            assert response.status_code == 401, response.text

            print("OK - JWT anterior permanece revocado tras reactivación")

            response = client.post(
                "/auth/login",
                json={
                    "numero_documento": usuarios["OPERADOR"]["documento"],
                    "password": usuarios["OPERADOR"]["password"]
                }
            )

            assert response.status_code == 200, response.text

            print("OK - Login después de reactivación")

            # Obtener el nuevo JWT
            nuevo_token_operador = response.json()["access_token"]

            nuevos_operador_headers = {
                "Authorization": f"Bearer {nuevo_token_operador}"
            }

            # Verificar acceso con el nuevo JWT
            response = client.get(
                "/auth/me",
                headers=nuevos_operador_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Nuevo JWT del operador válido")

            # Verificar nuevamente el JWT anterior
            response = client.get(
                "/auth/me",
                headers=operador_headers
            )

            assert response.status_code == 401, response.text

            print("OK - Nuevo login no recupera el JWT anterior")

            # Intentar activar una cuenta que ya está activa
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is True

            assert (
                operador.token_version
                == versiones_originales["OPERADOR"] + 1
            )

            print("OK - Activación repetida conserva la versión")

            # Verificar que el nuevo JWT continúa siendo válido
            response = client.get(
                "/auth/me",
                headers=nuevos_operador_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Activación repetida conserva la sesión actual")

            # 10. ASIGNAR DOMICILIO AL MENSAJERO
            assignment = Assignment(
                shipment_id=shipment.id,
                courier_id=courier.id,
                assigned_by=operador.id
            )

            db.add(assignment)

            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment.id,
                    status="ASIGNADO",
                    changed_by=operador.id
                )
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 1

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 409, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is True
            assert courier.active is True

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"]
            )

            print("OK - Domicilio ASIGNADO conserva la versión")

            print("OK - Desactivación bloqueada con domicilio ASIGNADO")

            # 11. REGISTRAR RECOGIDA
            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment.id,
                    status="RECOGIDO",
                    changed_by=mensajero.id
                )
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 1

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 409, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is True
            assert courier.active is True

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"]
            )

            print("OK - Domicilio RECOGIDO conserva la versión")

            print("OK - Desactivación bloqueada con domicilio RECOGIDO")

            # Verificar que el JWT original continúa siendo válido
            response = client.get(
                "/auth/me",
                headers=mensajero_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Desactivaciones rechazadas conservan la sesión")

            # 12. REGISTRAR ENTREGA
            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment.id,
                    status="ENTREGADO",
                    changed_by=mensajero.id
                )
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 0

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is False
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 1
            )

            print("OK - Primera revocación de sesiones del mensajero")

            print("OK - Mensajero desactivado después de entrega")

            # Verificar que el JWT original fue invalidado
            response = client.get(
                "/auth/me",
                headers=mensajero_headers
            )

            assert response.status_code == 401, response.text

            print("OK - JWT del mensajero desactivado rechazado")

            # 13. REACTIVAR MENSAJERO
            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is True
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 1
            )

            print("OK - Reactivación del mensajero conserva la versión")

            print("OK - Mensajero reactivado")
            print("OK - Estado operativo permanece inhabilitado")

            # Iniciar sesión nuevamente después de la reactivación
            response = client.post(
                "/auth/login",
                json={
                    "numero_documento": usuarios["MENSAJERO"]["documento"],
                    "password": usuarios["MENSAJERO"]["password"]
                }
            )

            assert response.status_code == 200, response.text

            resultado = response.json()

            assert resultado["must_change_password"] is False
            assert resultado["access_token"]

            # Conservar los encabezados del JWT anterior
            mensajero_headers_anterior = mensajero_headers.copy()

            # Actualizar los encabezados con el nuevo JWT
            mensajero_headers = {
                "Authorization": f"Bearer {resultado['access_token']}"
            }

            usuarios["MENSAJERO"]["headers"] = mensajero_headers

            print("OK - Nuevo JWT del mensajero obtenido tras reactivación")

            # Verificar que el nuevo JWT funciona correctamente
            response = client.get(
                "/auth/me",
                headers=mensajero_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Nuevo JWT del mensajero válido")

            # Verificar que el JWT original permanece revocado
            response = client.get(
                "/auth/me",
                headers=mensajero_headers_anterior
            )

            assert response.status_code == 401, response.text

            print("OK - JWT original del mensajero permanece revocado")

            # 14. CREAR SEGUNDO DOMICILIO
            shipment_2 = Shipment(
                client_id=cliente.id,
                origen_nombre="Remitente de prueba 2",
                origen_direccion="Calle 20 # 30-40",
                destino_nombre="Destinatario de prueba 2",
                destino_direccion="Calle 60 # 70-80",
                created_by=operador.id
            )

            db.add(shipment_2)
            db.flush()

            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment_2.id,
                    status="CREADO",
                    changed_by=operador.id
                )
            )

            # Habilitar operativamente al mensajero.

            courier.active = True

            db.add(
                Assignment(
                    shipment_id=shipment_2.id,
                    courier_id=courier.id,
                    assigned_by=operador.id
                )
            )

            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment_2.id,
                    status="ASIGNADO",
                    changed_by=operador.id
                )
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 1

            # 15. INHABILITACIÓN OPERATIVA
            courier.active = False

            db.commit()

            db.refresh(mensajero)

            assert mensajero.active is True

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 1
            )

            print("OK - Inhabilitación operativa no incrementa la versión")

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 409, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is True
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 1
            )

            print("OK - Desactivación rechazada conserva la versión")

            print(
                "OK - Mensajero inhabilitado con "
                "domicilios activos no puede desactivarse"
            )

            # Verificar que todavía puede acceder al sistema.

            response = client.get(
                "/auth/me",
                headers=mensajero_headers
            )

            assert response.status_code == 200, response.text

            print(
                "OK - Mensajero inhabilitado conserva "
                "el acceso al sistema"
            )

            # 16. CANCELAR DOMICILIO
            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment_2.id,
                    status="CANCELADO",
                    changed_by=operador.id
                )
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 0

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is False
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 2
            )

            print("OK - Segunda revocación de sesiones del mensajero")

            print("OK - Desactivación con domicilio CANCELADO")

            # Verificar que el segundo JWT fue revocado
            response = client.get(
                "/auth/me",
                headers=mensajero_headers
            )

            assert response.status_code == 401, response.text

            print("OK - Segundo JWT del mensajero revocado")

            # 17. REACTIVAR MENSAJERO
            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is True
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 2
            )

            print("OK - Segunda reactivación conserva la versión")

            # Comprobar ambos JWT anteriores
            for headers_anteriores in (
                mensajero_headers_anterior,
                mensajero_headers
            ):

                response = client.get(
                    "/auth/me",
                    headers=headers_anteriores
                )

                assert response.status_code == 401, response.text

            print("OK - Ambos JWT anteriores permanecen revocados")

            response = client.post(
                "/auth/login",
                json={
                    "numero_documento": usuarios["MENSAJERO"]["documento"],
                    "password": usuarios["MENSAJERO"]["password"]
                }
            )

            assert response.status_code == 200, response.text

            tercer_token_mensajero = response.json()["access_token"]

            tercer_mensajero_headers = {
                "Authorization": f"Bearer {tercer_token_mensajero}"
            }

            response = client.get(
                "/auth/me",
                headers=tercer_mensajero_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Tercer JWT del mensajero válido")

            # 18. ASIGNACIÓN HISTÓRICA CERRADA
            shipment_3 = Shipment(
                client_id=cliente.id,
                origen_nombre="Remitente de prueba 3",
                origen_direccion="Calle 30 # 40-50",
                destino_nombre="Destinatario de prueba 3",
                destino_direccion="Calle 70 # 80-90",
                created_by=operador.id
            )

            db.add(shipment_3)
            db.flush()

            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment_3.id,
                    status="CREADO",
                    changed_by=operador.id
                )
            )

            db.flush()

            courier.active = True

            asignacion_historica = Assignment(
                shipment_id=shipment_3.id,
                courier_id=courier.id,
                assigned_by=operador.id
            )

            db.add(asignacion_historica)

            db.add(
                ShipmentStatusHistory(
                    shipment_id=shipment_3.id,
                    status="ASIGNADO",
                    changed_by=operador.id
                )
            )

            db.flush()

            assert count_active_shipments(db, courier.id) == 1

            # Cerrar la asignación.

            asignacion_historica.unassigned_at = (
                asignacion_historica.assigned_at
            )

            db.commit()

            assert count_active_shipments(db, courier.id) == 0

            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(mensajero)
            db.refresh(courier)

            assert mensajero.active is False
            assert courier.active is False

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 3
            )

            print("OK - Tercera revocación de sesiones del mensajero")

            print("OK - Asignación histórica no impide desactivación")

            # Comprobar que el tercer JWT fue revocado
            response = client.get(
                "/auth/me",
                headers=tercer_mensajero_headers
            )

            assert response.status_code == 401, response.text

            print("OK - Tercer JWT del mensajero revocado")

            # 19. MENSAJERO SIN DOMICILIOS
            data = UserCreate(
                profile={
                    "nombre": "Mensajero sin domicilios",
                    "numero_documento": "99996003",
                    "correo": "99996003@example.com"
                },
                role="MENSAJERO"
            )

            nuevo_mensajero, _ = create_user(db, data)

            version_original_nuevo_mensajero = (
                nuevo_mensajero.token_version
            )

            assert version_original_nuevo_mensajero == 0

            nuevo_courier = Courier(
                user_id=nuevo_mensajero.id,
                active=True
            )

            db.add(nuevo_courier)
            db.commit()

            assert count_active_shipments(db, nuevo_courier.id) == 0

            response = client.patch(
                f"/users/{nuevo_mensajero.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(nuevo_mensajero)
            db.refresh(nuevo_courier)

            assert nuevo_mensajero.active is False
            assert nuevo_courier.active is False

            assert (
                nuevo_mensajero.token_version
                == version_original_nuevo_mensajero + 1
            )

            print("OK - Desactivación incrementa versión de cuenta nueva")

            print("OK - Mensajero sin domicilios desactivado")

            # 20. VERIFICACIÓN FINAL DEL VERSIONAMIENTO
            db.refresh(admin)
            db.refresh(operador)
            db.refresh(mensajero)
            db.refresh(nuevo_mensajero)

            # Verificar versiones finales
            assert (
                admin.token_version
                == versiones_originales["ADMIN"]
            )

            assert (
                operador.token_version
                == versiones_originales["OPERADOR"] + 1
            )

            assert (
                mensajero.token_version
                == versiones_originales["MENSAJERO"] + 3
            )

            assert (
                nuevo_mensajero.token_version
                == version_original_nuevo_mensajero + 1
            )

            assert admin.active is True

            print("OK - Versiones finales correctas")

            # Verificar que el administrador conserva sus permisos
            response = client.get(
                "/auth/test-admin",
                headers=admin_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Administrador conserva su sesión y permisos")

            # Verificar que el operador conserva su nueva sesión
            response = client.get(
                "/auth/me",
                headers=nuevos_operador_headers
            )

            assert response.status_code == 200, response.text

            print("OK - Operador conserva su nueva sesión")

            # Mostrar versiones finales
            print("\nVERSIONES FINALES")
            print(f"ADMIN: {admin.token_version}")
            print(f"OPERADOR: {operador.token_version}")
            print(f"MENSAJERO: {mensajero.token_version}")
            print(f"NUEVO MENSAJERO: {nuevo_mensajero.token_version}")

            print("\nTODAS LAS PRUEBAS SUPERADAS")

    finally:

        app.dependency_overrides.pop(get_db, None)

        db.close()

        transaction.rollback()

        print("ROLLBACK externo ejecutado")


        