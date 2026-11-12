from sqlalchemy import BigInteger, Identity, UniqueConstraint
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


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



