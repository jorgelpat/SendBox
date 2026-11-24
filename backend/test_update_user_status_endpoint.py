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

                datos["headers"] = headers

            admin_headers = usuarios["ADMIN"]["headers"]
            operador_headers = usuarios["OPERADOR"]["headers"]
            mensajero_headers = usuarios["MENSAJERO"]["headers"]

            print("Usuarios autenticados correctamente")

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

            # 8. DESACTIVAR OPERADOR
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": False}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is False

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

            # 9. REACTIVAR OPERADOR
            response = client.patch(
                f"/users/{operador.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

            db.refresh(operador)

            assert operador.active is True

            print("OK - Operador reactivado")

            response = client.post(
                "/auth/login",
                json={
                    "numero_documento": usuarios["OPERADOR"]["documento"],
                    "password": usuarios["OPERADOR"]["password"]
                }
            )

            assert response.status_code == 200, response.text

            print("OK - Login después de reactivación")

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

            print("OK - Desactivación bloqueada con domicilio RECOGIDO")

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

            print("OK - Mensajero desactivado después de entrega")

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

            print("OK - Mensajero reactivado")
            print("OK - Estado operativo permanece inhabilitado")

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

            print("OK - Desactivación con domicilio CANCELADO")

            # 17. REACTIVAR MENSAJERO
            response = client.patch(
                f"/users/{mensajero.id}/status",
                headers=admin_headers,
                json={"active": True}
            )

            assert response.status_code == 200, response.text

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

            print("OK - Asignación histórica no impide desactivación")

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

            print("OK - Mensajero sin domicilios desactivado")

            print("\nTODAS LAS PRUEBAS SUPERADAS")

    finally:

        app.dependency_overrides.pop(get_db, None)

        db.close()

        transaction.rollback()

        print("ROLLBACK externo ejecutado")


        