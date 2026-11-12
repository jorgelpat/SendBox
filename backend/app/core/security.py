import secrets
import string

from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()

# Convertir contraseña en hash seguro
def hash_password(password: str) -> str:
    return password_hash.hash(password)

# Verificar si una contraseña coincide con el hash
def verify_password(
        plain_password: str,
        hashed_password: str
) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )

# Genera una contraseña temporal aleatoria
def generate_temporary_password(length: int = 16) -> str:
    if length < 12:
        raise ValueError(
            "La contraseña debe tener al menos 12 caracteres."
        )

    alphabet = string.ascii_letters + string.digits

    return "".join(
        secrets.choice(alphabet)
        for _ in range(length)
    )



