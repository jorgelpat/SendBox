from datetime import datetime

from sqlalchemy import(
    BigInteger, 
    String, 
    Boolean, 
    DateTime, 
    ForeignKey, 
    Text, 
    Identity, 
    Integer,
    CheckConstraint,
    text
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

from typing import TYPE_CHECKING



if TYPE_CHECKING:
    from models.user_profile import UserProfile
    from app.models.role import Role

class User(Base):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "token_version >= 0",
            name="chk_users_token_version"
        ),
    )

    # Identity(always=True) indica que postgre genera el identificador automáticamente
    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    user_profile_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("user_profiles.id", name="fk_users_profile"),
        unique=True,
        nullable=False
    )

    username: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true")
    )

    must_change_password: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true")
    )

    token_version: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text("0")
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()")
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("now()")
    )

    profile: Mapped["UserProfile | None"] = relationship(
        "UserProfile",
        back_populates="user",
        uselist=False
    )

    roles: Mapped[list["Role"]] = relationship(
        "Role",
        # con secondary="user_roles" le indicamos a SQLAlchemy que debe usar la tabla intermedia user_roles para establecer la relación
        secondary="user_roles",
        back_populates="users"
    )

    courier: Mapped["Courier | None"] = relationship(
        back_populates="user",
        uselist=False
    )

    created_shipments: Mapped[list["Shipment"]] = relationship(
        back_populates="creator"
    )

    shipment_status_changes: Mapped[list["ShipmentStatusHistory"]] = relationship(
        back_populates="changed_by_user"
    )

    created_assignments: Mapped[list["Assignment"]] = relationship(
        back_populates="assigned_by_user"
    )

    auth_sessions: Mapped[list["AuthSession"]] = relationship(
        back_populates="user",
    )


