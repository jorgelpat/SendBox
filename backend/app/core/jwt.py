import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM = "HS256"
EXPIRE_MINUTES = 30

if not SECRET_KEY:
    raise RuntimeError(
        "JWT_SECRET_KEY no está configurada."
    )


def create_access_token(
    user_id: int, 
    token_version: int
) -> str:
    
    expiration = datetime.now(timezone.utc) + timedelta(
        minutes=EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expiration,
        "iat": datetime.now(timezone.utc),
        "type": "access",
        "token_version": token_version
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_access_token(token: str) -> tuple[int, int]:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={
                "require": ["sub", "exp", "iat", "type", "token_version"]
            }
        )

        if payload.get("type") != "access":
            raise ValueError("Tipo de token inválido")

        user_id = payload.get("sub")

        if (
            not isinstance(user_id, str)
            or not user_id.isdecimal()
            or int(user_id) <= 0
        ):
            raise ValueError("Identificador inválido")

        token_version = payload["token_version"]

        if type(token_version) is not int or token_version < 0:
            raise ValueError("Versión de token inválida")

        return int(user_id), token_version

    except (jwt.InvalidTokenError, ValueError) as exc:
        raise ValueError(
            "Token inválido o expirado"
        ) from exc
