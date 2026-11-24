from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Identity,
    func,
)
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class ShipmentStatusHistory(Base):
    __tablename__ = "shipment_status_history"

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    shipment_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "shipments.id",
            name="fk_status_history_shipment"
        ),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        ENUM(
            "CREADO",
            "ASIGNADO",
            "RECOGIDO",
            "ENTREGADO",
            "CANCELADO",
            name="shipment_status",
            create_type=False
        ),
        nullable=False
    )

    changed_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_status_history_user"
        ),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    shipment: Mapped["Shipment"] = relationship(
        back_populates="status_history"
    )

    changed_by_user: Mapped["User"] = relationship(
        back_populates="shipment_status_changes"
    )