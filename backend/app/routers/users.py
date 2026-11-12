from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import User
from app.schemas.user import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Usuarios"]
)
# Le indicamos a fastapi que la respuesta será una lista de usuarios con la estructura definida en UserResponse
@router.get("/", response_model=list[UserResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    consulta = select(User).order_by(User.id)

    # Devolvemos directamente los objetos ORM
    usuarios = db.scalars(consulta).all()

    return usuarios
