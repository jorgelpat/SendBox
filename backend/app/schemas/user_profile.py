from pydantic import(
    Field,
    BaseModel, 
    ConfigDict,
    EmailStr,
    field_validator
)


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
    correo: EmailStr = Field(max_length=255)

    @field_validator("correo")
    @classmethod
    def normalizar_correo(cls, value: str) -> str:
        return value.strip().lower()


class UserProfileResponse(BaseModel):
    id: int
    nombre: str
    numero_documento: str
    telefono: str | None
    correo: EmailStr = Field(max_length=255)
    email_verified: bool

    model_config = ConfigDict(from_attributes=True)


class UserProfileUpdate(BaseModel):
    nombre: str | None = None
    numero_documento: str | None = None
    telefono: str | None = None
    correo: EmailStr | None = Field(default=None, max_length=255)

    @field_validator("correo")
    @classmethod
    def validar_correo(cls, value: str | None) -> str:
        if value is None:
            raise ValueError("El correo no puede ser nulo")

        return value.strip().lower()


