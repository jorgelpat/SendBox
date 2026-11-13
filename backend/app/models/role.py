from sqlalchemy import BigInteger, Identity, UniqueConstraint
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import TYPE_CHECKING

from app.database import Base


if TYPE_CHECKING:
    from app.models.user import User

class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        ENUM(
            "ADMIN",
            "OPERADOR",
            "MENSAJERO",
            name="user_role",
            create_type=False
        ),
        nullable=False,
        unique=True
    )

    users: Mapped[list["User"]] = relationship(
        "User",
        # con secondary="user_roles" le indicamos a SQLAlchemy que debe usar la tabla intermedia user_roles para establecer la relación
        secondary="user_roles",
        back_populates="roles"
    )



