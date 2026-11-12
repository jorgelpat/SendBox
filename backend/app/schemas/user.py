from pydantic import BaseModel, ConfigDict

class UserResponse(BaseModel):
    id: int
    username: str
    active: bool

    # from_attributes=True permite que pydantic construya la respuesta leyendo los atributos de nuestros objetos SQLAlchemy
    model_config = ConfigDict(from_attributes=True)

