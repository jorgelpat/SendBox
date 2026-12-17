from datetime import datetime, timedelta, timezone
from unittest.mock import patch
from uuid import uuid4

from sqlalchemy import select, func, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import engine
from app.core.security import(
    hash_password,
    hash_refresh_token,
)
from app.models import(
    User,
    UserProfile,
    AuthSession,
    RefreshToken,
)
from app.services.auth_session_service import(
    create_auth_session,
    SesionUsuarioInvalidaError,
    CambioPasswordObligatorioError,
)


def create_test_user(
    db: Session,
    active: bool = True,
    must_change_password: bool = False,
) -> User:

    unique_value = uuid4().hex

    profile = UserProfile(
        nombre="Usuario prueba sesiones",
        numero_documento=unique_value[:20],
        correo=f"{unique_value}@example.com",
    )

    db.add(profile)
    db.flush()

    user = User(
        user_profile_id=profile.id,
        username=f"usr_{profile.id}",
        password_hash=hash_password("PasswordPrueba123"),
        active=active,
        must_change_password=must_change_password,
        token_version=1,
    )

    db.add(user)
    db.flush()

    return user


def count_sessions(db: Session, user_id: int) -> int:

    return db.scalar(
        select(func.count(AuthSession.id))
        .where(AuthSession.user_id == user_id)
    )


with engine.connect() as connection:

    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint",
        expire_on_commit=False,
    )

    try:

        # Verificar el entorno antes de modificar datos
        database = db.scalar(
            text("SELECT current_database()")
        )

        if database != "sendbox_test":
            raise RuntimeError(
                "Prueba cancelada: base de datos incorrecta"
            )

        print(f"\nBase de datos verificada: {database}")

        # Preparar usuarios de prueba
        user = create_test_user(db)

        inactive_user = create_test_user(
            db,
            active=False,
        )

        temporary_user = create_test_user(
            db,
            must_change_password=True,
        )

        stale_user = create_test_user(db)

        user_id = user.id
        inactive_user_id = inactive_user.id
        temporary_user_id = temporary_user.id
        stale_user_id = stale_user.id

        db.commit()

        print("\n=== BLOQUE 1: CREACION DE SESION ===")

        before_creation = datetime.now(timezone.utc)

        auth_session, refresh_token = create_auth_session(
            db,
            user,
        )

        after_creation = datetime.now(timezone.utc)

        session_id = auth_session.id

        assert session_id is not None

        db.expire_all()

        stored_session = db.get(
            AuthSession,
            session_id,
        )

        assert stored_session is not None
        assert stored_session.user_id == user_id
        assert stored_session.token_version == 1
        assert stored_session.revoked_at is None

        assert count_sessions(db, user_id) == 1

        print("BLOQUE 1: OK")


        print("\n=== BLOQUE 2: ALMACENAMIENTO DEL HASH ===")

        token_record = db.scalar(
            select(RefreshToken)
            .where(
                RefreshToken.session_id == session_id
            )
        )

        assert token_record is not None
        assert token_record.id is not None
        assert token_record.used_at is None

        assert isinstance(refresh_token, str)
        assert len(refresh_token) == 43

        assert len(token_record.token_hash) == 64

        assert token_record.token_hash == hash_refresh_token(
            refresh_token
        )

        assert token_record.token_hash != refresh_token

        assert db.scalar(
            select(func.count(RefreshToken.id))
            .where(
                RefreshToken.session_id == session_id
            )
        ) == 1

        print("BLOQUE 2: OK")


        print("\n=== BLOQUE 3: DURACION DE LA SESION ===")

        assert (
            before_creation
            <= stored_session.created_at
            <= after_creation
        )

        assert (
            stored_session.expires_at
            - stored_session.created_at
        ) == timedelta(days=7)

        assert token_record.created_at == stored_session.created_at

        print("BLOQUE 3: OK")


        print("\n=== BLOQUE 4: MULTIPLES SESIONES ===")

        second_session, second_token = create_auth_session(
            db,
            user,
        )

        second_session_id = second_session.id

        assert second_session_id != session_id
        assert second_session.user_id == user_id
        assert second_session.token_version == 1

        assert second_token != refresh_token

        second_record = db.scalar(
            select(RefreshToken)
            .where(
                RefreshToken.session_id == second_session_id
            )
        )

        assert second_record is not None
        assert second_record.used_at is None

        assert second_record.token_hash == hash_refresh_token(
            second_token
        )

        assert (
            second_record.token_hash
            != token_record.token_hash
        )

        assert count_sessions(db, user_id) == 2

        db.refresh(stored_session)
        db.refresh(token_record)

        assert stored_session.revoked_at is None
        assert token_record.used_at is None

        print("BLOQUE 4: OK")


        print("\n=== BLOQUE 5: USUARIO INACTIVO ===")

        try:
            create_auth_session(db, inactive_user)

        except SesionUsuarioInvalidaError:
            pass

        else:
            raise AssertionError(
                "Se permitio crear una sesion "
                "para un usuario inactivo."
            )

        assert count_sessions(
            db,
            inactive_user_id,
        ) == 0

        print("BLOQUE 5: OK")


        print("\n=== BLOQUE 6: CONTRASENA TEMPORAL ===")

        try:
            create_auth_session(db, temporary_user)

        except CambioPasswordObligatorioError:
            pass

        else:
            raise AssertionError(
                "Se permitio crear una sesion normal "
                "con contrasena temporal."
            )

        assert count_sessions(
            db,
            temporary_user_id,
        ) == 0

        print("BLOQUE 6: OK")


        print("\n=== BLOQUE 7: VERSION DESACTUALIZADA ===")

        original_version = stale_user.token_version

        # Modificar PostgreSQL sin actualizar el objeto ORM
        db.execute(
            text(
                "UPDATE users "
                "SET token_version = token_version + 1 "
                "WHERE id = :user_id"
            ),
            {"user_id": stale_user_id},
        )

        assert stale_user.token_version == original_version

        try:
            create_auth_session(db, stale_user)

        except SesionUsuarioInvalidaError:
            pass

        else:
            raise AssertionError(
                "Se permitio crear una sesion "
                "con credenciales desactualizadas."
            )

        assert (
            stale_user.token_version
            == original_version + 1
        )

        assert count_sessions(
            db,
            stale_user_id,
        ) == 0

        print("BLOQUE 7: OK")


        print("\n=== BLOQUE 8: INTEGRIDAD TRANSACCIONAL ===")

        # Conservar los registros de los bloques anteriores
        db.commit()

        sessions_before = count_sessions(
            db, 
            user_id,
        )

        tokens_before = db.scalar(
            select(func.count(RefreshToken.id))
            .join(
                AuthSession,
                RefreshToken.session_id == AuthSession.id,
            )
            .where(AuthSession.user_id == user_id)
        )

        # Forzar un token repetido para provocar
        # una violacion de la restriccion UNIQUE del hash
        with patch(
            "app.services.auth_session_service.generate_refresh_token",
            return_value=refresh_token,
        ):

            try:
                create_auth_session(db, user)

            except IntegrityError as error:

                assert (
                    error.orig.diag.constraint_name
                    == "uq_refresh_tokens_hash"
                )

                db.rollback()

            else:
                raise AssertionError(
                    "Se permitio almacenar un hash duplicado."
                )

            assert count_sessions(
            db,
            user_id,
        ) == sessions_before

        tokens_after = db.scalar(
            select(func.count(RefreshToken.id))
            .join(
                AuthSession,
                RefreshToken.session_id == AuthSession.id,
            )
            .where(AuthSession.user_id == user_id)
        )

        assert tokens_after == tokens_before

        assert db.get(
            AuthSession,
            session_id,
        ) is not None

        assert db.get(
            AuthSession,
            second_session_id,
        ) is not None

        print("BLOQUE 8: OK")


        print("\nTODAS LAS VALIDACIONES FUERON SATISFACTORIAS.")

    finally:

        db.close()
        transaction.rollback()

        print("\nRollback externo ejecutado.")








