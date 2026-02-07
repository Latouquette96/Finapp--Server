import time
from sqlalchemy.orm import Session
from database.models.enums import EstadoCuota
from database.schemas.schemas import CompromisoCreate
from database.models.models import Compromiso, Cuota

def crear_compromiso(
    db: Session,
    compromiso: CompromisoCreate
):
    # 1️⃣ Crear compromiso
    db_compromiso = Compromiso(
        fecha_compromiso=compromiso.fechaCompromiso,
        categoria=compromiso.categoria,
        tipo_pago_compromiso=compromiso.tipoPagoCompromiso,
        titulo=compromiso.titulo,
        descripcion=compromiso.descripcion,
        responsable=compromiso.responsable,
        monto_original=compromiso.montoOriginal,
        monto_final=compromiso.montoFinal,
        num_cuotas=compromiso.numCuotas,
        created_at=int(time.time() * 1000)
    )

    db.add(db_compromiso)
    db.flush()

    # 2️⃣ Generar cuotas automáticamente
    cuotas = []
    if compromiso.numCuotas > 0:
        monto_por_cuota = compromiso.montoFinal // compromiso.numCuotas

        for numero in range(1, compromiso.numCuotas + 1):
            cuota = Cuota(
                compromiso_id=db_compromiso.id,
                numero=numero,
                monto=monto_por_cuota,
                fecha_vencimiento=compromiso.fechaCompromiso,
                estado=EstadoCuota.PENDIENTE
            )
            cuotas.append(cuota)

    db.add_all(cuotas)
    db.commit()
    db.refresh(db_compromiso)

    return db_compromiso


def obtener_compromiso(db: Session, compromiso_id: int):
    return (
        db.query(Compromiso)
        .filter(Compromiso.id == compromiso_id)
        .first()
    )


def listar_compromisos(db: Session):
    return db.query(Compromiso).all()
