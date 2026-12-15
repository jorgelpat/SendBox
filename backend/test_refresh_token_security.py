import re

from app.core.security import(
    generate_refresh_token,
    hash_refresh_token
)


print("\n=== BLOQUE 1: FORMATO DEL REFRESH TOKEN ===")

token = generate_refresh_token()

assert isinstance(token, str)
assert len(token) == 43
assert re.fullmatch(r"[A-Za-z0-9_-]{43}", token)

print("BLOQUE 1: OK")


print("\n=== BLOQUE 2: GENERACION DE TOKENS DIFERENTES ===")

tokens = [
    generate_refresh_token()
    for _ in range(1000)
]

assert len(tokens) == 1000
assert len(set(tokens)) == 1000

print("BLOQUE 2: OK")


print("\n=== BLOQUE 3: FORMATO DEL HASH ===")

token_hash = hash_refresh_token(token)

assert isinstance(token_hash, str)
assert len(token_hash) == 64
assert re.fullmatch(r"[0-9a-f]{64}", token_hash)
assert token_hash != token

print("BLOQUE 3: OK")


print("\n=== BLOQUE 4: CONSISTENCIA DEL HASH ===")

hash_1 = hash_refresh_token(token)
hash_2 = hash_refresh_token(token)

assert hash_1 == hash_2

print("BLOQUE 4: OK")


print("\n=== BLOQUE 5: HASHES DIFERENTES ===")

hashes = [
    hash_refresh_token(value)
    for value in tokens
]

assert len(hashes) == 1000
assert len(set(hashes)) == 1000

print("BLOQUE 5: OK")


print("\n=== BLOQUE 6: RESULTADO SHA-256 CONOCIDO ===")

expected_hash = (
    "ba7816bf8f01cfea414140de5dae2223"
    "b00361a396177a9cb410ff61f20015ad"
)

assert hash_refresh_token("abc") == expected_hash

print("BLOQUE 6: OK")


print("\nTODAS LAS VALIDACIONES FUERON SATISFACTORIAS.")





