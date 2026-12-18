import jwt

from datetime import timedelta

from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import select, text, func
from sqlalchemy.orm import Session

from app.main import app
from app.database import engine
from app.dependencies import get_db
from app.models import Role, AuthSession, RefreshToken
from app.schemas.user import UserCreate
from app.services.user_service import create_user
from app.core.jwt import SECRET_KEY, ALGORITHM
from app.core.security import hash_refresh_token


def probar_login():

    with engine.connect() as connection:

        transaction = connection.begin()

        db = Session(
            bind=connection,
            join_transaction_mode="create_savepoint",
            expire_on_commit=False,
        )

        def override_get_db():
            yield db

        app.dependency_overrides[get_db] = override_get_db

        try:

            # Verificar la base de datos de pruebas
            database = db.scalar(
                text("SELECT current_database()")
            )

            if database != "sendbox_test":
                raise RuntimeError(
                    "Prueba cancelada: base de datos incorrecta"
                )

            print(f"Base de datos verificada: {database}")

            # Buscar un rol existente
            role = db.scalar(select(Role).limit(1))

            assert role is not None, (
                "No hay roles registrados"
            )

            # Crear usuario temporal
            datos = UserCreate.model_validate({
                "profile": {
                    "nombre": "usuario prueba login",
                    "numero_documento": "9999999999",
                    "telefono": None,
                    "correo": "auth@example.com"
                },
                "role": role.name
            })

            user, temporary_password = create_user(db, datos)

            # Confirmar los datos de prueba dentro del SAVEPOINT
            db.commit()

            user_id = user.id

            def obtener_conteos():

                total_sesiones = db.scalar(
                    select(func.count())
                    .select_from(AuthSession)
                    .where(AuthSession.user_id == user_id)
                )

                total_tokens = db.scalar(
                    select(func.count())
                    .select_from(RefreshToken)
                    .join(
                        AuthSession,
                        RefreshToken.session_id == AuthSession.id
                    )
                    .where(AuthSession.user_id == user_id)
                )

                return total_sesiones, total_tokens

            # Verificar el estado inicial
            assert obtener_conteos() == (0, 0), (
                "El usuario ya tiene sesiones o refresh tokens"
            )

            print("OK: usuario sin sesiones ni refresh tokens")

            with TestClient(app) as client:

                # Login correcto
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200, response.text

                resultado = response.json()

                assert resultado["token_type"] == "bearer"
                assert resultado["must_change_password"] is True
                assert resultado["refresh_token"] is None

                assert obtener_conteos() == (0, 0)

                assert (
                    response.headers.get("Cache-Control")
                    == "no-store"
                )

                print("OK: login correcto")
                print("OK: login restringido sin refresh token")
                print("OK: login restringido sin registros de sesión")
                print("OK: cabecera Cache-Control correcta")

                # Validar token JWT
                payload = jwt.decode(
                    resultado["access_token"],
                    SECRET_KEY,
                    algorithms=[ALGORITHM]
                )

                assert payload["sub"] == str(user.id)
                assert payload["type"] == "access"
                assert payload["token_version"] == user.token_version

                print("OK: token JWT válido")

                # Contraseña incorrecta
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": "clave_incorrecta"
                    }
                )

                assert response.status_code == 401
                assert payload["token_version"] == user.token_version

                assert (
                    response.headers.get("WWW-Authenticate")
                    == "Bearer"
                )

                print("OK: contraseña incorrecta rechazada")

                # Documento inexistente
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "0000000000",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 401

                print("OK: documento inexistente rechazado")

                # Usuario inactivo
                user.active = False
                db.flush()

                # Conservar la desactivación dentro
                # de la transacción externa
                db.commit()

                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 401

                print("OK: usuario inactivo rechazado")

                # Restaurar el estado activo del usuario de prueba
                user.active = True
                db.flush()
                db.commit()

                # Obtener un nuevo access token restringido
                response = client.post(
                    "/auth/login",
                    json={
                        "numero_documento": "9999999999",
                        "password": temporary_password
                    }
                )

                assert response.status_code == 200

                resultado = response.json()

                assert resultado["must_change_password"] is True
                assert resultado["refresh_token"] is None
                assert obtener_conteos() == (0, 0)

                headers = {
                    "Authorization": (
                        f"Bearer {resultado['access_token']}"
                    )
                }

                # Completar el cambio obligatorio de la contraseña
                nueva_password = "ClaveNuevaSegura2026!"

                response = client.post(
                    "/auth/change-password",
                    headers=headers,
                    json={
                        "current_password": temporary_password,
                        "new_password": nueva_password
                    }
                )

                assert response.status_code == 200

                db.expire_all()

                assert user.must_change_password is False
                assert obtener_conteos() == (0, 0)

                version_esperada = user.token_version

                print("OK: usuario preparado para login normal")

                # Registrar las sesiones de tokens generados
                sesiones_creadas = set()
                tokens_generados = set()

                # Realizar inicios de sesión independientes
                for numero_login in range(1, 3):

                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": "9999999999",
                            "password": nueva_password
                        }
                    )

                    assert response.status_code == 200

                    resultado = response.json()

                    # Validar la respuesta
                    assert resultado["token_type"] == "bearer"
                    assert resultado["must_change_password"] is False

                    refresh_token = resultado["refresh_token"]

                    assert isinstance(refresh_token, str)
                    assert refresh_token
                    assert refresh_token not in tokens_generados

                    assert (
                        response.headers.get("Cache-Control")
                        == "no-store"
                    )

                    # Validar el JWT
                    payload = jwt.decode(
                        resultado["access_token"],
                        SECRET_KEY,
                        algorithms=[ALGORITHM]
                    )

                    assert payload["sub"] == str(user_id)
                    assert payload["type"] == "access"

                    assert (
                        payload["token_version"]
                        == version_esperada
                    )

                    # Consultar el estado actualizado en PostgreSQL
                    db.expire_all()

                    assert obtener_conteos() == (
                        numero_login,
                        numero_login
                    )

                    # Calcular el hash del refresh token recibido
                    hash_esperado = hash_refresh_token(
                        refresh_token
                    )

                    # Buscar el registro correspondiente
                    registro_token = db.scalar(
                        select(RefreshToken)
                        .join(
                            AuthSession,
                            RefreshToken.session_id == AuthSession.id
                        )
                        .where(
                            AuthSession.user_id == user_id,
                            RefreshToken.token_hash == hash_esperado
                        )
                    )

                    assert registro_token is not None
                    assert registro_token.token_hash == hash_esperado
                    assert registro_token.token_hash != refresh_token
                    assert len(registro_token.token_hash) == 64
                    assert registro_token.used_at is None

                    # Recuperar la sesión asociada
                    sesion = db.get(
                        AuthSession,
                        registro_token.session_id
                    )

                    assert sesion is not None
                    assert sesion.user_id == user_id
                    assert sesion.token_version == version_esperada
                    assert sesion.revoked_at is None

                    assert (
                        sesion.expires_at - sesion.created_at
                        == timedelta(days=7)
                    )

                    # Comprobar que la sesión sea independiente
                    assert sesion.id not in sesiones_creadas

                    sesiones_creadas.add(sesion.id)
                    tokens_generados.add(refresh_token)

                    print(f"OK: login normal {numero_login}")
                    print("OK: JWT y refresh token válidos")
                    print("OK: hash almacenado correctamente")
                    print("OK: sesión y duración correctas")

                # Comprobar el resultado de ambos inicios de sesión
                assert len(sesiones_creadas) == 2
                assert len(tokens_generados) == 2
                assert obtener_conteos() == (2, 2)

                print("OK: múltiples sesiones independientes")

                # Verificar el estado anterior al fallo
                assert obtener_conteos() == (2, 2)

                conteos_durante_fallo = []

                # Simular un error al generar el access token
                def simular_fallo_access_token(*args, **kwargs):

                    conteos_durante_fallo.append(
                        obtener_conteos()
                    )

                    raise RuntimeError(
                        "Fallo interno simulado"
                    )

                # Sustituir temporalmente la generación del JWT
                with patch(
                    "app.routers.auth.create_access_token",
                    side_effect=simular_fallo_access_token
                ) as mock_access_token:

                    response = client.post(
                        "/auth/login",
                        json={
                            "numero_documento": "9999999999",
                            "password": nueva_password
                        }
                    )

                # Verificar que el fallo realmente fue provocado
                mock_access_token.assert_called_once()

                assert conteos_durante_fallo == [(3, 3)]

                print("OK: fallo provocado después de crear la sesión")

                # Verificar la respuesta HTTP
                assert response.status_code == 500

                assert response.json() == {
                    "detail": "Error interno de autenticación"
                }

                print("OK: error interno controlado")

                # Verificar el rollback del endpoint
                assert obtener_conteos() == (2, 2)

                print("OK: sesión y refresh token revertidos")

                # Comprobar que las sesiones anteriores se conservan
                sesiones_restantes = set(
                    db.scalars(
                        select(AuthSession.id)
                        .where(AuthSession.user_id == user_id)
                    ).all()
                )

                assert sesiones_restantes == sesiones_creadas

                # Comprobar que los hashes anteriores se conservan
                hashes_restantes = set(
                    db.scalars(
                        select(RefreshToken.token_hash)
                        .join(
                            AuthSession,
                            RefreshToken.session_id == AuthSession.id
                        )
                        .where(AuthSession.user_id == user_id)
                    ).all()
                )

                hashes_esperados = {
                    hash_refresh_token(token)
                    for token in tokens_generados
                }

                assert hashes_restantes == hashes_esperados

                print("OK: sesiones y tokens anteriores conservados")
                print("OK: atomicidad transaccional verificada")

            print("Todas las pruebas HTTP finalizaron correctamente.")

        finally:

            # Limpiar la configuración de prueba
            app.dependency_overrides.pop(get_db, None)

            # Cerrar la sesión y revertir la transacción externa
            db.close()
            transaction.rollback()

            print("Rollback externo ejecutado.")


if __name__ == "__main__":
    probar_login()

