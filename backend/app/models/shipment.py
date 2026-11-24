from datetime import datetime

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    __table_args__ = (
        CheckConstraint(
            "TRIM(origen_direccion) <> ''",
            name="chk_shipments_origen_direccion"
        ),
        CheckConstraint(
            "TRIM(destino_direccion) <> ''",
            name="chk_shipments_destino_direccion"
        ),
        CheckConstraint(
            "TRIM(origen_nombre) <> ''",
            name="chk_shipments_origen_nombre"
        ),
        CheckConstraint(
            "TRIM(destino_nombre) <> ''",
            name="chk_shipments_destino_nombre"
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    client_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("clients.id", name="fk_shipments_client"),
        nullable=False
    )

    origen_nombre: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    origen_direccion: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    origen_telefono: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    destino_nombre: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    destino_direccion: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    destino_telefono: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    created_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", name="fk_shipments_created_by"),
        nullable=False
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

    client: Mapped["Client"] = relationship(
        back_populates="shipments"
    )

    creator: Mapped["User"] = relationship(
        back_populates="created_shipments"
    )

    status_history: Mapped[list["ShipmentStatusHistory"]] = relationship(
        back_populates="shipment",
        order_by="ShipmentStatusHistory.id"
    )

    assignments: Mapped[list["Assignment"]] = relationship(
        back_populates="shipment"
    )


