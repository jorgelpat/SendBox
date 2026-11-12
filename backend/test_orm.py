from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database import SessionLocal
from app.models import User

def probar_usuarios():
    with SessionLocal() as db:
        consulta = (
            select(User)
            .options(selectinload(User.profile))
            .limit(5)
        )

        usuarios = db.scalars(consulta).all()

        if not usuarios:
            print("No hay usuarios registrados.")
            return

        for usuario in usuarios:
            print(f"ID: {usuario.id}")
            print(f"Usuario: {usuario.username}")
            print(f"Activo: {usuario.active}")

            if usuario.profile is not None:
                print(f"Nombre: {usuario.profile.nombre}")
                print(f"Documento: {usuario.profile.numero_documento}")
            else:
                print("Sin perfil asociado")

            print("--------------------------")


if __name__ == "__main__":
    probar_usuarios()

