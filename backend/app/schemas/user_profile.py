from pydantic import BaseModel, Field, ConfigDict


class UserProfileCreate(BaseModel):
    nombre: str = Field(
        min_length=2,
        max_length=150
    )

    numero_documento: str = Field(
        min_length=5,
        max_length=30
    )

    telefono: str | None = None
    correo: str | None = None


class UserProfileResponse(BaseModel):
    id: int
    nombre: str
    numero_documento: str
    telefono: str | None
    correo: str | None

    model_config = ConfigDict(from_attributes=True)


class UserProfileUpdate(BaseModel):
    nombre: str | None = None
    numero_documento: str | None = None
    telefono: str | None = None
    correo: str | None = None


