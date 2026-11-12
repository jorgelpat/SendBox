from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import User

router = APIRouter(
    prefix="/users",
    tags=["Usuarios"]
)

@router.get("/")
def listar_usuarios(db: Session = Depends(get_db)):
    consulta = select(User.id, User.username, User.active)

    resultados = db.execute(consulta).all()

    return [
        {
            "id": usuario.id,
            "username": usuario.username,
            "active": usuario.active
        }
        for usuario in resultados
    ]
