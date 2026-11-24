from datetime import datetime

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    Identity,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Client(Base):
    __tablename__ = "clients"

    __table_args__ = (
        CheckConstraint(
            "NULLIF(TRIM(nombre), '') IS NOT NULL "
            "OR NULLIF(TRIM(razon_social), '') IS NOT NULL",
            name="chk_clients_nombre_razon_social"
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    nombre: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    razon_social: Mapped[str | None] = mapped_column(
        String(200),
        nullable=True
    )

    telefono: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    correo: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )

    shipments: Mapped[list["Shipment"]] = relationship(
        back_populates="client"
    )

    