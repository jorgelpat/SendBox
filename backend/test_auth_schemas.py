from pydantic import ValidationError

from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    RefreshRequest,
    RefreshResponse,
    ChangePasswordRequest
)


"""Cuando los datos no cumplen con las validaciones 
del modelo, Pydantic genera un ValidationError. 
Este error es capturado por except, que ejecuta 
return y termina la función sin propagar la excepción.

Si los datos cumplen perfectamente con las validaciones, 
no se genera ninguna excepción. Por lo tanto, Python 
continúa ejecutando el código y llega a raise, que 
genera intencionalmente un AssertionError."""
def verificar_rechazo(schema, **datos):
    try:
        schema(**datos)
    except ValidationError:
        return

    raise AssertionError (
        f"{schema.__name__} acepto datos inválidos."
    )


print("\n=== BLOQUE 1: LOGIN REQUEST ===")

login = LoginRequest(
    numero_documento="123456789",
    password="Password123!"
)

assert login.numero_documento == "123456789"
assert login.password == "Password123!"

verificar_rechazo(
    LoginRequest,
    numero_documento="",
    password="Password123!"
)

verificar_rechazo(
    LoginRequest,
    numero_documento="123456789",
    password=""
)

print("BLOQUE 1: OK")


print("\n=== BLOQUE 2: LOGIN RESPONSE ===")

login_anterior = LoginResponse(
    access_token="access_token_prueba",
    must_change_password=False
)

assert login_anterior.refresh_token is None
assert login_anterior.token_type == "bearer"

login_normal = LoginResponse(
    access_token="access_token_prueba",
    must_change_password=False,
    refresh_token="refresh_token_prueba"
)

assert login_normal.refresh_token == "refresh_token_prueba"

login_restringido = LoginResponse(
    access_token="access_token_restringido",
    must_change_password=True
)

assert login_restringido.must_change_password is True
assert login_restringido.refresh_token is None

print("BLOQUE 2: OK")


print("\n=== BLOQUE 3: REFRESH REQUEST ===")

refresh = RefreshRequest(
    refresh_token="refresh_token_prueba"
)

assert refresh.refresh_token == "refresh_token_prueba"

assert RefreshRequest(refresh_token="a").refresh_token == "a"

assert len(
    RefreshRequest(refresh_token="a" * 512).refresh_token
) == 512

verificar_rechazo(RefreshRequest)

verificar_rechazo(
    RefreshRequest,
    refresh_token=""
)

verificar_rechazo(
    RefreshRequest,
    refresh_token=None
)

verificar_rechazo(
    RefreshRequest,
    refresh_token="a" * 513
)

print("BLOQUE 3: OK")


print("\n=== BLOQUE 4: REFRESH RESPONSE ===")

response = RefreshResponse(
    access_token="nuevo_access_token",
    refresh_token="nuevo_refresh_token"
)

assert response.access_token == "nuevo_access_token"
assert response.refresh_token == "nuevo_refresh_token"
assert response.token_type == "bearer"

verificar_rechazo(
    RefreshResponse,
    access_token="nuevo_access_token"
)

verificar_rechazo(
    RefreshResponse,
    refresh_token="nuevo_refresh_token"
)

verificar_rechazo(
    RefreshResponse,
    access_token="nuevo_access_token",
    refresh_token=None
)

print("BLOQUE 4: OK")


print("\n=== BLOQUE 5: CHANGE PASSWORD REQUEST ===")

password = ChangePasswordRequest(
    current_password="PasswordAnterior123!",
    new_password="PasswordNueva123!"
)

assert password.new_password == "PasswordNueva123!"

assert len(
    ChangePasswordRequest(
        current_password="anterior",
        new_password="a" * 12
    ).new_password
) == 12

assert len(
    ChangePasswordRequest(
        current_password="anterior",
        new_password="a" * 128
    ).new_password
) == 128

verificar_rechazo(
    ChangePasswordRequest,
    current_password="anterior",
    new_password="a" * 11
)

verificar_rechazo(
    ChangePasswordRequest,
    current_password="anterior",
    new_password="a" * 129
)

print("BLOQUE 5: OK")

print("\nTODAS LAS VALIDACIONES FUERON SATISFACTORIAS.")





