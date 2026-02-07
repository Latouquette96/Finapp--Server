from pydantic import BaseModel, Field
from database.models.enums import EstadoCuota, MetodoPago, CategoriaCompromiso, TipoPagoCompromiso

# ---------- PAGO ----------

class PagoBase(BaseModel):
    fechaPago: int
    monto: int
    metodo: MetodoPago
    descripcion: str

class PagoResponse(PagoBase):
    id: int
    fechaPago: int = Field(alias = "fecha_pago")

    model_config = {
        "from_attributes": True
    }


# ---------- CUOTA ----------

class CuotaBase(BaseModel):
    numero: int
    monto: int
    fechaVencimiento: int
    estado: EstadoCuota

class CuotaResponse(CuotaBase):
    id: int
    pagos: list[PagoResponse] = []
    fechaVencimiento: int = Field(alias = "fecha_vencimiento")

    model_config = {
        "from_attributes": True
    }


# ---------- COMPROMISO ----------

class CompromisoBase(BaseModel):
    fechaCompromiso: int
    categoria: CategoriaCompromiso
    tipoPagoCompromiso: TipoPagoCompromiso
    titulo: str
    descripcion: str
    responsable: str
    montoOriginal: int
    montoFinal: int
    numCuotas: int

# Schema específico para crear un compromiso
class CompromisoCreate(CompromisoBase):
    pass

class CompromisoResponse(CompromisoBase):
    id: int
    fechaCompromiso: int = Field(alias = "fecha_compromiso")
    tipoPagoCompromiso: TipoPagoCompromiso = Field(alias = "tipo_pago_compromiso")
    montoOriginal: int = Field(alias = "monto_original")
    montoFinal: int = Field(alias = "monto_final")
    numCuotas: int = Field(alias = "num_cuotas")
    cuotas: list[CuotaResponse] = []

    model_config = {
        "from_attributes": True
    }