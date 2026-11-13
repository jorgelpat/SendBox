from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    numero_documento: str = Field(min_length=1)
    password: str = Field(min_length=1)


