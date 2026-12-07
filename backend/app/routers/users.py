from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.dependencies import get_db, require_roles
from app.models import User
from app.schemas.user import (
    UserResponse, 
    UserCreate, 
    UserCreateResponse, 
    UserDetailResponse, 
    UserStatusUpdate, 
    UserPasswordResetRequest, 
    UserPasswordResetResponse
)
from app.schemas.user_profile import UserProfileUpdate
from app.services.user_service import (
    create_user,
    update_user,    
    update_user_status,
    reset_user_password,
    CorreoDuplicadoError,
    DocumentoDuplicadoError,
    RolNoEncontradoError,
    UsuarioNoEncontradoError,
    DatosInvalidosError,
    AutodesactivacionError,
    DomiciliosActivosError,
    AutorrestablecimientoError,
    ContrasenaAdministradorIncorrectaError,
    SesionAdministradorInvalidaError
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

    except (DocumentoDuplicadoError, CorreoDuplicadoError) as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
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
        user = update_user(
            db=db,
            user_id=user_id,
            data=data,
            current_user=current_user
        )

        db.commit()
        db.refresh(user)

        return user

    except SesionAdministradorInvalidaError as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error),
            headers={"WWW-Authenticate": "Bearer"}
        )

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

    except (DocumentoDuplicadoError, CorreoDuplicadoError) as error:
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


@router.patch(
    "/{user_id}/status",
    response_model=UserDetailResponse
)
def actualizar_estado_usuario(
    user_id: int,
    data: UserStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN"))
):
    try:
        user = update_user_status(
            db=db,
            user_id=user_id,
            active=data.active,
            current_user=current_user
        )

        db.commit()
        db.refresh(user)

        return user

    except SesionAdministradorInvalidaError as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error),
            headers={"WWW-Authenticate": "Bearer"}
        )

    except UsuarioNoEncontradoError as error:
        db.rollback()

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except AutodesactivacionError as error:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except DomiciliosActivosError as error:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


@router.post(
    "/{user_id}/reset-password",
    response_model=UserPasswordResetResponse,
    status_code=status.HTTP_200_OK
)
def reset_password_endpoint(
    user_id: int,
    data: UserPasswordResetRequest,
    response: Response,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN"))
):

    try:
        user, temporary_password = reset_user_password(
            db=db,
            user_id=user_id,
            current_user=current_user,
            current_password=data.current_password.get_secret_value()
        )

        db.commit()
        db.refresh(user)

        response.headers["Cache-Control"] = "no-store"

        return UserPasswordResetResponse(
            user_id=user.id,
            temporary_password=temporary_password,
            must_change_password=user.must_change_password
        )

    except SesionAdministradorInvalidaError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"}
        )

    except ContrasenaAdministradorIncorrectaError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )

    except UsuarioNoEncontradoError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

    except AutorrestablecimientoError as e:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
