from datetime import datetime, timedelta, timezone

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.database import engine
from app.models import (
    User,
    UserProfile,
    AuthSession,
    RefreshToken,
)


with engine.connect() as connection:
    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint",
        expire_on_commit=False,
    )

    try:
        print("\n=== BLOQUE 1: CREAR USUARIOS ===")

        profile_a = UserProfile(
            nombre="Usuario A Prueba ORM",
            numero_documento="99996001",
            correo="orm_a@example.com",
        )

        profile_b = UserProfile(
            nombre="Usuario B Prueba ORM",
            numero_documento="99996002",
            correo="orm_b@example.com",
        )

        db.add_all([profile_a, profile_b])
        db.flush()

        user_a = User(
            user_profile_id=profile_a.id,
            username=f"usr_{profile_a.id}",
            password_hash="hash_simulado_para_pruebas",
            active=True,
            must_change_password=False,
            token_version=1,
        )

        user_b = User(
            user_profile_id=profile_b.id,
            username=f"usr_{profile_b.id}",
            password_hash="hash_simulado_para_pruebas",
            active=True,
            must_change_password=False,
            token_version=1,
        )

        db.add_all([user_a, user_b])
        db.flush()

        assert user_a.id is not None
        assert user_b.id is not None
        assert user_a.id != user_b.id

        assert user_a.token_version == 1
        assert user_b.token_version == 1

        assert user_a.active is True
        assert user_b.active is True

        assert user_a.must_change_password is False
        assert user_b.must_change_password is False

        print(f"Usuario A creado: ID {user_a.id}")
        print(f"Usuario B creado: ID {user_b.id}")

        print("BLOQUE 1: OK")


        print("\n=== BLOQUE 2: CREAR SESIONES ===")

        now = datetime.now(timezone.utc)
        expiration = now + timedelta(days=7)

        session_a1 = AuthSession(
            user_id=user_a.id,
            token_version=user_a.token_version,
            created_at=now,
            expires_at=expiration,
        )

        session_a2 = AuthSession(
            user_id=user_a.id,
            token_version=user_a.token_version,
            created_at=now,
            expires_at=expiration,
        )

        session_b1 = AuthSession(
            user_id=user_b.id,
            token_version=user_b.token_version,
            created_at=now,
            expires_at=expiration,
        )

        db.add_all([
            session_a1,
            session_a2,
            session_b1,
        ])

        db.flush()

        sessions = [
            session_a1,
            session_a2,
            session_b1,
        ]

        assert len({session.id for session in sessions}) == 3

        assert session_a1.user_id == user_a.id
        assert session_a2.user_id == user_a.id
        assert session_b1.user_id == user_b.id

        for session in sessions:
            assert session.id is not None
            assert session.token_version == 1
            assert session.revoked_at is None
            assert session.expires_at > session.created_at

            assert (
                session.expires_at - session.created_at
                == timedelta(days=7)
            )

            print(
                f"Sesion ID: {session.id} | "
                f"Usuario ID: {session.user_id} | "
                f"Version: {session.token_version}"
            )

        total_sessions = db.scalar(
            select(func.count(AuthSession.id))
        )

        assert total_sessions == 3

        print(f"Total de sesiones: {total_sessions}")
        print("BLOQUE 2: OK")

        print("\n=== BLOQUE 3: CREAR REFRESH TOKENS ===")

        token_a1 = RefreshToken(
            session_id=session_a1.id,
            token_hash="a" * 64,
            created_at=datetime.now(timezone.utc),
        )

        token_a2 = RefreshToken(
            session_id=session_a2.id,
            token_hash="b" * 64,
            created_at=datetime.now(timezone.utc),
        )

        token_b1 = RefreshToken(
            session_id=session_b1.id,
            token_hash="c" * 64,
            created_at=datetime.now(timezone.utc),
        )

        db.add_all([
            token_a1,
            token_a2,
            token_b1,
        ])

        db.flush()

        tokens = [
            token_a1,
            token_a2,
            token_b1,
        ]

        assert len({token.id for token in tokens}) == 3
        assert len({token.token_hash for token in tokens}) == 3

        assert token_a1.session_id == session_a1.id
        assert token_a2.session_id == session_a2.id
        assert token_b1.session_id == session_b1.id

        for token in tokens:
            assert token.id is not None
            assert len(token.token_hash) == 64
            assert token.used_at is None

            print(
                f"Token ID: {token.id} | "
                f"Sesion ID: {token.session_id} | "
                f"Longitud hash: {len(token.token_hash)} | "
                f"Used at: {token.used_at}"
            )

        total_tokens = db.scalar(
            select(func.count(RefreshToken.id))
        )

        unused_tokens = db.scalar(
            select(func.count(RefreshToken.id))
            .where(RefreshToken.used_at.is_(None))
        )

        assert total_tokens == 3
        assert unused_tokens == 3

        print(f"Total de Refresh Tokens: {total_tokens}")
        print(f"Tokens sin utilizar: {unused_tokens}")
        print("BLOQUE 3: OK")


        print("\n=== BLOQUE 4: RELACIONES BIDIRECCIONALES ===")

        db.expire_all()

        # 1. Relacion User -> AuthSession

        assert len(user_a.auth_sessions) == 2
        assert len(user_b.auth_sessions) == 1

        assert session_a1 in user_a.auth_sessions
        assert session_a2 in user_a.auth_sessions
        assert session_b1 in user_b.auth_sessions

        print("User -> AuthSession: OK")

        # 2. Relacion AuthSession -> User

        assert session_a1.user is user_a
        assert session_a2.user is user_a
        assert session_b1.user is user_b

        print("AuthSession -> User: OK")

        # 3. Relacion AuthSession -> RefreshToken

        assert len(session_a1.refresh_tokens) == 1
        assert len(session_a2.refresh_tokens) == 1
        assert len(session_b1.refresh_tokens) == 1

        assert token_a1 in session_a1.refresh_tokens
        assert token_a2 in session_a2.refresh_tokens
        assert token_b1 in session_b1.refresh_tokens

        print("AuthSession -> RefreshToken: OK")

        # 4. Relacion RefreshToken -> AuthSession

        assert token_a1.session is session_a1
        assert token_a2.session is session_a2
        assert token_b1.session is session_b1

        print("RefreshToken -> AuthSession: OK")

        # 5. Navegacion entre tres modelos

        assert token_a1.session.user is user_a
        assert token_a2.session.user is user_a
        assert token_b1.session.user is user_b

        print("RefreshToken -> AuthSession -> User: OK")

        # 6. Aislamiento entre usuarios

        assert session_b1 not in user_a.auth_sessions
        assert session_a1 not in user_b.auth_sessions
        assert session_a2 not in user_b.auth_sessions

        assert token_b1 not in session_a1.refresh_tokens
        assert token_a2 not in session_a1.refresh_tokens

        print("Aislamiento entre usuarios y sesiones: OK")

        print("BLOQUE 4: OK")


        print("\n=== BLOQUE 5: ROTACION DE REFRESH TOKENS ===")

        original_session_id = session_a1.id
        original_expiration = session_a1.expires_at
        original_version = session_a1.token_version
        original_created_at = session_a1.created_at

        # 1. Primera rotacion

        token_a1.used_at = datetime.now(timezone.utc)

        db.flush()

        token_a1_v2 = RefreshToken(
            session_id=session_a1.id,
            token_hash="d" * 64,
            created_at=datetime.now(timezone.utc),
        )

        db.add(token_a1_v2)
        db.flush()

        db.expire_all()

        assert token_a1.used_at is not None
        assert token_a1_v2.used_at is None

        assert token_a1_v2.session_id == session_a1.id
        assert len(session_a1.refresh_tokens) == 2

        unused_tokens_a1 = [
            token
            for token in session_a1.refresh_tokens
            if token.used_at is None
        ]

        assert len(unused_tokens_a1) == 1
        assert unused_tokens_a1[0] is token_a1_v2

        print("Primera rotacion: OK")

        # 2. Segunda rotacion

        token_a1_v2.used_at = datetime.now(timezone.utc)

        db.flush()

        token_a1_v3 = RefreshToken(
            session_id=session_a1.id,
            token_hash="e" * 64,
            created_at=datetime.now(timezone.utc),
        )

        db.add(token_a1_v3)
        db.flush()

        db.expire_all()

        assert token_a1.used_at is not None
        assert token_a1_v2.used_at is not None
        assert token_a1_v3.used_at is None

        assert token_a1_v3.session_id == session_a1.id
        assert len(session_a1.refresh_tokens) == 3

        unused_tokens_a1 = [
            token
            for token in session_a1.refresh_tokens
            if token.used_at is None
        ]

        assert len(unused_tokens_a1) == 1
        assert unused_tokens_a1[0] is token_a1_v3

        print("Segunda rotacion: OK")

        # 3. Verificar que la sesion no fue modificada

        assert session_a1.id == original_session_id
        assert session_a1.expires_at == original_expiration
        assert session_a1.token_version == original_version
        assert session_a1.created_at == original_created_at
        assert session_a1.revoked_at is None

        assert user_a.token_version == 1

        print("Datos originales de la sesion conservados: OK")

        # 4. Verificar las demas sesiones

        assert token_a2.used_at is None
        assert token_b1.used_at is None

        assert len(session_a2.refresh_tokens) == 1
        assert len(session_b1.refresh_tokens) == 1

        assert session_a2.revoked_at is None
        assert session_b1.revoked_at is None

        assert user_b.token_version == 1

        print("Aislamiento de las demas sesiones: OK")

        # 5. Verificar cantidades totales

        total_tokens = db.scalar(
            select(func.count(RefreshToken.id))
        )

        used_tokens = db.scalar(
            select(func.count(RefreshToken.id))
            .where(RefreshToken.used_at.is_not(None))
        )

        unused_tokens = db.scalar(
            select(func.count(RefreshToken.id))
            .where(RefreshToken.used_at.is_(None))
        )

        assert total_tokens == 5
        assert used_tokens == 2
        assert unused_tokens == 3

        print(f"Total de Refresh Tokens: {total_tokens}")
        print(f"Tokens utilizados: {used_tokens}")
        print(f"Tokens sin utilizar: {unused_tokens}")

        print("BLOQUE 5: OK")


        print("\n=== BLOQUE 6: REVOCACION DE SESIONES ===")

        # 1. Funcion auxiliar para validar sesiones

        def is_session_valid(session: AuthSession) -> bool:
            return (
                session.revoked_at is None
                and session.expires_at > datetime.now(timezone.utc)
                and session.token_version == session.user.token_version
                and session.user.active
                and not session.user.must_change_password
            )

        assert is_session_valid(session_a1)
        assert is_session_valid(session_a2)
        assert is_session_valid(session_b1)

        print("Estado inicial de las sesiones: OK")

        # 2. Revocacion individual

        session_a1.revoked_at = datetime.now(timezone.utc)

        db.flush()
        db.expire_all()

        assert session_a1.revoked_at is not None
        assert not is_session_valid(session_a1)

        assert is_session_valid(session_a2)
        assert is_session_valid(session_b1)

        assert user_a.token_version == 1
        assert user_b.token_version == 1

        print("Revocacion individual: OK")

        # 3. Revocacion global

        user_a.token_version += 1

        db.flush()
        db.expire_all()

        assert user_a.token_version == 2

        assert session_a1.token_version == 1
        assert session_a2.token_version == 1

        assert not is_session_valid(session_a1)
        assert not is_session_valid(session_a2)

        assert session_a2.revoked_at is None

        assert user_b.token_version == 1
        assert is_session_valid(session_b1)

        print("Revocacion global: OK")

        # 4. Crear una nueva sesion para el usuario A

        new_session_time = datetime.now(timezone.utc)

        session_a3 = AuthSession(
            user_id=user_a.id,
            token_version=user_a.token_version,
            created_at=new_session_time,
            expires_at=new_session_time + timedelta(days=7),
        )

        db.add(session_a3)
        db.flush()

        token_a3 = RefreshToken(
            session_id=session_a3.id,
            token_hash="f" * 64,
            created_at=datetime.now(timezone.utc),
        )

        db.add(token_a3)
        db.flush()

        db.expire_all()

        assert session_a3.token_version == 2
        assert session_a3.revoked_at is None

        assert is_session_valid(session_a3)

        assert token_a3.used_at is None
        assert token_a3.session is session_a3

        assert len(user_a.auth_sessions) == 3
        assert len(session_a3.refresh_tokens) == 1

        print("Nueva sesion despues de revocacion global: OK")

        # 5. Verificar el estado final de las sesiones

        all_sessions = db.scalars(
            select(AuthSession).order_by(AuthSession.id)
        ).all()

        valid_sessions = [
            session
            for session in all_sessions
            if is_session_valid(session)
        ]

        invalid_sessions = [
            session
            for session in all_sessions
            if not is_session_valid(session)
        ]

        assert len(all_sessions) == 4
        assert len(valid_sessions) == 2
        assert len(invalid_sessions) == 2

        assert session_a3 in valid_sessions
        assert session_b1 in valid_sessions

        assert session_a1 in invalid_sessions
        assert session_a2 in invalid_sessions

        print("Estado final de las sesiones: OK")

        # 6. Verificar la conservacion de los tokens

        total_tokens = db.scalar(
            select(func.count(RefreshToken.id))
        )

        used_tokens = db.scalar(
            select(func.count(RefreshToken.id))
            .where(RefreshToken.used_at.is_not(None))
        )

        unused_tokens = db.scalar(
            select(func.count(RefreshToken.id))
            .where(RefreshToken.used_at.is_(None))
        )

        assert total_tokens == 6
        assert used_tokens == 2
        assert unused_tokens == 4

        print(f"Total de sesiones: {len(all_sessions)}")
        print(f"Sesiones validas: {len(valid_sessions)}")
        print(f"Sesiones invalidas: {len(invalid_sessions)}")

        print(f"Total de Refresh Tokens: {total_tokens}")
        print(f"Tokens utilizados: {used_tokens}")
        print(f"Tokens sin utilizar: {unused_tokens}")

        print("BLOQUE 6: OK")

    finally:
        db.close()
        transaction.rollback()

        print("\nROLLBACK ejecutado correctamente.")