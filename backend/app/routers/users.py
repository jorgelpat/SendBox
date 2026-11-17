from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.dependencies import get_db, require_roles
from app.models import User
from app.schemas.user import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Usuarios"]
)
# Solo ADMIN y OPERADOR pueden consultar usuarios
@router.get("/", response_model=list[UserResponse])
def listar_usuarios(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN", "OPERADOR")
    )
):
    consulta = select(User).order_by(User.id)

    # Devolvemos directamente los objetos ORM
    usuarios = db.scalars(consulta).all()

    return usuarios
