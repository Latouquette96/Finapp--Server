from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import Base, engine
from database.schemas.schemas import CompromisoCreate, CompromisoResponse, CuotaResponse, PagoBase, PagoResponse, EstadoCuota
from database.database import SessionLocal, engine
from crud.crud_compromisos import crear_compromiso, listar_compromisos, obtener_compromiso
from crud.crud_cuotas import obtener_cuotas_por_compromiso, actualizar_estado_cuota
from crud.crud_pagos import crear_pago, listar_pagos_por_cuota

# Crear tablas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Compromisos y Pagos")

# Dependencia DB
def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:
        db.close()


# ----------------------
# ENDPOINTS COMPROMISO
# ----------------------

@app.post("/compromisos/", response_model=CompromisoResponse)
def app_crear_compromiso(compromiso: CompromisoCreate, db: Session = Depends(get_db)):
    return crear_compromiso(db, compromiso)


@app.get("/compromisos/", response_model=list[CompromisoResponse])
def app_listar_compromisos(db: Session = Depends(get_db)):
    return listar_compromisos(db)


@app.get("/compromisos/{compromiso_id}", response_model=CompromisoResponse)
def app_obtener_compromiso(compromiso_id: int, db: Session = Depends(get_db)):
    compromiso = obtener_compromiso(db, compromiso_id)
    if not compromiso:
        raise HTTPException(status_code=404, detail="Compromiso no encontrado")
    return compromiso


# ----------------------
# ENDPOINTS CUOTA
# ----------------------

@app.get("/compromisos/{compromiso_id}/cuotas/", response_model=list[CuotaResponse])
def app_listar_cuotas_compromiso(compromiso_id: int, db: Session = Depends(get_db)):
    cuotas = obtener_cuotas_por_compromiso(db, compromiso_id)
    return cuotas


@app.patch("/cuotas/{cuota_id}/estado/", response_model=CuotaResponse)
def app_actualizar_estado_cuota(cuota_id: int, estado: EstadoCuota, db: Session = Depends(get_db)):
    cuota = actualizar_estado_cuota(db, cuota_id, estado)
    if not cuota:
        raise HTTPException(status_code=404, detail="Cuota no encontrada")
    return cuota


# ----------------------
# ENDPOINTS PAGO
# ----------------------

@app.post("/cuotas/{cuota_id}/pagos/", response_model=PagoResponse)
def app_crear_pago_cuota(cuota_id: int, pago: PagoBase, db: Session = Depends(get_db)):
    db_pago = crear_pago(db, cuota_id, pago)
    if not db_pago:
        raise HTTPException(status_code=404, detail="Cuota no encontrada")
    return db_pago


@app.get("/cuotas/{cuota_id}/pagos/", response_model=list[PagoResponse])
def app_listar_pagos_cuota(cuota_id: int, db: Session = Depends(get_db)):
    return listar_pagos_por_cuota(db, cuota_id)
