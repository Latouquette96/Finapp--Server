from sqlalchemy import (Column, Integer, String, BigInteger, Enum, ForeignKey)
from sqlalchemy.orm import relationship
from database.database import Base
from database.models.enums import CategoriaCompromiso, TipoPagoCompromiso, EstadoCuota, MetodoPago

class Compromiso(Base):
    __tablename__ = "compromisos"

    id = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    fecha_compromiso = Column(Integer, nullable=False)

    categoria = Column(Enum(CategoriaCompromiso), nullable=False)
    tipo_pago_compromiso = Column(Enum(TipoPagoCompromiso), nullable=False)

    titulo = Column(String, nullable=False)
    descripcion = Column(String, nullable=False)
    responsable = Column(String, nullable=False)

    monto_original = Column(BigInteger, nullable=False)
    monto_final = Column(BigInteger, nullable=False)

    num_cuotas = Column(Integer, default=0)
    created_at = Column(BigInteger, default=0)

    # Relación
    cuotas = relationship(
        "Cuota",
        back_populates="compromiso",
        cascade="all, delete-orphan"
    )


class Cuota(Base):
    __tablename__ = "cuotas"

    id = Column(Integer, primary_key=True, unique=True, autoincrement=True)
    compromiso_id = Column(
        BigInteger,
        ForeignKey("compromisos.id", ondelete="CASCADE"),
        nullable=False
    )

    numero = Column(Integer, nullable=False)
    monto = Column(BigInteger, nullable=False)
    fecha_vencimiento = Column(Integer, nullable=False)
    estado = Column(Enum(EstadoCuota), nullable=False)

    # Relaciones
    compromiso = relationship(
        "Compromiso",
        back_populates="cuotas"
    )
    
    pagos = relationship(
        "Pago",
        back_populates="cuota",
        cascade="all, delete-orphan"
    )


class Pago(Base):
    __tablename__ = "pagos"

    id = Column(Integer, primary_key=True, unique=True, autoincrement=True, nullable=False)
    cuota_id = Column(
        BigInteger,
        ForeignKey("cuotas.id", ondelete="CASCADE"),
        nullable=False
    )

    fecha_pago = Column(Integer, nullable=False)
    monto = Column(BigInteger, nullable=False)
    metodo = Column(Enum(MetodoPago), nullable=False)
    descripcion = Column(String, nullable=False)

    # Relación
    cuota = relationship(
        "Cuota", 
        back_populates="pagos"
    )
