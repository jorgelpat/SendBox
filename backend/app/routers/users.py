from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.dependencies import get_db, require_roles
from app.models import User
from app.schemas.user import UserResponse, UserCreate, UserCreateResponse, UserDetailResponse
from app.schemas.user_profile import UserProfileUpdate
from app.services.user_service import (
    create_user,
    update_user,
    DocumentoDuplicadoError,
    RolNoEncontradoError,
    UsuarioNoEncontradoError,
    DatosInvalidosError
)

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


@router.post("/", response_model=UserCreateResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(
    data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN")
    )
):
    try:
        # Crear usuario, perfil y asociacion con el rol
        user, temporary_password = create_user(db, data)

        # Confirmar los cambios en PostgreSQL
        db.commit()

        # Actualizar los datos del objeto ORM
        db.refresh(user)

        return UserCreateResponse(
            user=UserResponse.model_validate(user),
            temporary_password=temporary_password
        )

    except DocumentoDuplicadoError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El número de documento ya está registrado"
        )

    except RolNoEncontradoError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El rol indicado no existe."
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe un usuario con los datos proporcionados."
        )


@router.get("/{user_id}", response_model=UserDetailResponse)
def obtener_usuario(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN", "OPERADOR")
    )
):
    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe."
        )

    return user

@router.patch("/{user_id}", response_model=UserDetailResponse)
def actualizar_usuario(
    user_id: int,
    data: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("ADMIN")
    )
):
    try:
        user = update_user(db, user_id, data)

        db.commit()
        db.refresh(user)

        return user

    except UsuarioNoEncontradoError as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

    except DatosInvalidosError as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

    except DocumentoDuplicadoError as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Los datos proporcionados incumplen una restricción de integridad"
        )

