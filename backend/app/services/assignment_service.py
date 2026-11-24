from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models import Assignment, ShipmentStatusHistory


def count_active_shipments(db: Session, courier_id: int) -> int:

    ultimo_estado = (
        select(ShipmentStatusHistory.status)
        .where(
            ShipmentStatusHistory.shipment_id == Assignment.shipment_id
        )
        .order_by(ShipmentStatusHistory.id.desc())
        .limit(1)
        .correlate(Assignment)
        .scalar_subquery()
    )

    consulta = (
        select(func.count(Assignment.id))
        .where(
            Assignment.courier_id == courier_id,
            Assignment.unassigned_at.is_(None),
            ultimo_estado.in_(["ASIGNADO", "RECOGIDO"])
        )
    )

    return db.scalar(consulta) or 0