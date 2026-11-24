from datetime import datetime

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Assignment(Base):
    __tablename__ = "assignments"

    __table_args__ = (
        CheckConstraint(
            "unassigned_at IS NULL OR unassigned_at >= assigned_at",
            name="chk_assignments_dates"
        ),
        Index(
            "uq_assignments_active_shipment",
            "shipment_id",
            unique=True,
            postgresql_where=text("unassigned_at IS NULL")
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True
    )

    shipment_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "shipments.id",
            name="fk_assignments_shipment"
        ),
        nullable=False
    )

    courier_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "couriers.id",
            name="fk_assignments_courier"
        ),
        nullable=False
    )

    assigned_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_assignments_assigned_by"
        ),
        nullable=False
    )

    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    unassigned_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    shipment: Mapped["Shipment"] = relationship(
        back_populates="assignments"
    )

    courier: Mapped["Courier"] = relationship(
        back_populates="assignments"
    )

    assigned_by_user: Mapped["User"] = relationship(
        back_populates="created_assignments"
    )



    