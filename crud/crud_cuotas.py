from sqlalchemy.orm import Session
from database.models.models import Cuota
from database.models.enums import EstadoCuota

def obtener_cuotas_por_compromiso(
    db: Session,
    compromiso_id: int
):
    return (
        db.query(Cuota)
        .filter(Cuota.compromiso_id == compromiso_id)
        .all()
    )


def actualizar_estado_cuota(
    db: Session,
    cuota_id: int,
    estado: EstadoCuota
):
    cuota = (
        db.query(Cuota)
        .filter(Cuota.id == cuota_id)
        .first()
    )

    if not cuota:
        return None

    cuota.estado = estado
    db.commit()
    db.refresh(cuota)
    return cuota
