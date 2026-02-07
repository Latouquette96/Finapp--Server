from sqlalchemy.orm import Session
from database.models.models import Pago, Cuota
from database.models.enums import EstadoCuota


def crear_pago(db: Session, cuota_id: int, pago):
    cuota = (
        db.query(Cuota)
        .filter(Cuota.id == cuota_id)
        .first()
    )

    if not cuota:
        return None

    db_pago = Pago(
        cuota_id=cuota_id,
        fecha_pago=pago.fechaPago,
        monto=pago.monto,
        metodo=pago.metodo,
        descripcion=pago.descripcion
    )

    db.add(db_pago)

    # 🔁 Recalcular estado de la cuota
    total_pagado = sum(p.monto for p in cuota.pagos) + pago.monto

    if total_pagado >= cuota.monto:
        cuota.estado = EstadoCuota.PAGADA

    db.commit()
    db.refresh(db_pago)
    return db_pago


def listar_pagos_por_cuota(db: Session, cuota_id: int):
    return (
        db.query(Pago)
        .filter(Pago.cuota_id == cuota_id)
        .all()
    )
