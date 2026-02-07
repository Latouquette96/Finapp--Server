from enum import Enum

class CategoriaCompromiso(str, Enum):
    PERSONAL = "PERSONAL"
    LABORAL = "LABORAL"
    FAMILIAR = "FAMILIAR"
    OTRO = "OTRO"
    DEUDAS = "DEUDAS"
    PRESTAMOS = "PRESTAMOS"
    TARJETAS = "TARJETAS"
    SERVICIOS = "SERVICIOS"
    ALQUILER = "ALQUILER"
    IMPUESTOS = "IMPUESTOS"
    SEGUROS = "SEGUROS"
    SUSCRIPCIONES = "SUSCRIPCIONES"
    SALUD = "SALUD"
    EDUCACION = "EDUCACION"
    TRANSPORTE = "TRANSPORTE"
    PROVEEDORES = "PROVEEDORES"
    RECORDATORIOS = "RECORDATORIOS"
    OTROS = "OTROS"

    def descripcion(self) -> str:
        descripciones = {
            "PERSONAL": "Compromisos de índole personal.",
            "LABORAL": "Compromisos relacionados con el ámbito laboral.",
            "FAMILIAR": "Compromisos vinculados a la familia.",
            "DEUDAS": "Compromisos relacionados con deudas adquiridas.",
            "PRESTAMOS": "Compromisos de pago de préstamos obtenidos.",
            "TARJETAS": "Compromisos asociados a pagos con tarjetas de crédito o débito.",
            "SERVICIOS": "Compromisos relacionados con servicios contratados.",
            "ALQUILER": "Compromisos de pago de alquileres.",
            "IMPUESTOS": "Compromisos relacionados con el pago de impuestos.",
            "SEGUROS": "Compromisos vinculados a pólizas de seguros.",
            "SUSCRIPCIONES": "Compromisos de pago por suscripciones a servicios.",
            "SALUD": "Compromisos relacionados con gastos de salud.",
            "EDUCACION": "Compromisos vinculados a gastos educativos.",
            "TRANSPORTE": "Compromisos relacionados con gastos de transporte.",
            "PROVEEDORES": "Compromisos con proveedores de bienes o servicios.",
            "RECORDATORIOS": "Compromisos para recordar pagos o acciones futuras.",
            "OTROS": "Compromisos que no encajan en otras categorías."
        }
        return descripciones.get(self.value, "Categoría desconocida.")

class TipoPagoCompromiso(str, Enum):
    EFECTIVO = "EFECTIVO"
    TARJETA = "TARJETA"
    TRANSFERENCIA = "TRANSFERENCIA"

class EstadoCuota(str, Enum):
    PENDIENTE = "PENDIENTE"
    PAGADA = "PAGADA"
    VENCIDA = "VENCIDA"
    PAGO_PARCIAL = "PAGO PARCIAL"
    CONDONADA = "CONDONADA"
    CANCELADA = "CANCELADA"

    def descripcion(self) -> str:
        descripciones = {
            "PENDIENTE": "La cuota está pendiente de pago.",
            "PAGADA": "La cuota ha sido pagada en su totalidad.",
            "VENCIDA": "La cuota ha vencido y no ha sido pagada.",
            "PAGO_PARCIAL": "La cuota recibió uno o más pagos, pero el importe total aún no fue cubierto.",
            "CONDONADA": "La cuota fue eximida de pago por una decisión administrativa.",
            "CANCELADA": "La cuota fue anulada y no admite pagos."
        }
        return descripciones.get(self.value, "Estado desconocido.")

class MetodoPago(str, Enum):
    EFECTIVO = "EFECTIVO"
    TARJETA = "TARJETA"
    TRANSFERENCIA = "TRANSFERENCIA"