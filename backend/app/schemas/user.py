from pydantic import BaseModel, ConfigDict, Field, SecretStr
from typing import Literal

from app.schemas.user_profile import (
    UserProfileCreate, 
    UserProfileResponse
)


class UserResponse(BaseModel):
    id: int
    username: str
    active: bool

    # from_attributes=True permite que pydantic construya la respuesta leyendo los atributos de nuestros objetos SQLAlchemy
    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    profile: UserProfileCreate
    # Pydantic rechazará cualquier rol que no corresponda a los definidos en Literal
    role: Literal["ADMIN", "OPERADOR", "MENSAJERO"]


class UserCreateResponse(BaseModel):
    user: UserResponse
    temporary_password: str


class UserDetailResponse(UserResponse):
    must_change_password: bool
    profile: UserProfileResponse | None = None


class UserStatusUpdate(BaseModel):
    active: bool


class UserPasswordResetResponse(BaseModel):
    user_id: int
    temporary_password: str
    must_change_password: bool


class UserPasswordResetRequest(BaseModel):
    # SecretStr oculta el contenido cuando imprimimos la representación del objeto a diferencia de str
    current_password: SecretStr
