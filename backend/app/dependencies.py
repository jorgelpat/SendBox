from collections.abc import Iterator
from sqlalchemy.orm import Session
from app.database import SessionLocal


# Esto abre una sesión de base de datos y la cierra cuando termina
def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db



