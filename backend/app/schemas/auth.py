from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    numero_documento: str = Field(min_length=1)
    password: str = Field(min_length=1)

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    must_change_password: bool

class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=12, max_length=128)


