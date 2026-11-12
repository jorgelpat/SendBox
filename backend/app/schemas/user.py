from pydantic import BaseModel, ConfigDict, Field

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


class UserDetailResponse(UserResponse):
    must_change_password: bool
    profile: UserProfileResponse | None = None


