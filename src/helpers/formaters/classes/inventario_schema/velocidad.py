from datetime import datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class Velocidad(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        nombre: str,
        valor_estandar: Decimal | None = None,
        unidad: str | None = None,
        categoria: str | None = None,
        observacion: str | None = None,
        CreadoEn: datetime,
        CreadoPor: int | None = None,
        ActualizadoEn: datetime | None = None,
        ActualizadoPor: int | None = None,
        EliminadoEn: datetime | None = None,
        EliminadoPor: int | None = None,
        IpOrigen: str | None = None,
        AgenteUsuario: str | None = None,
    ) -> None:
        self.id = id
        self.nombre = nombre
        self.valor_estandar = valor_estandar
        self.unidad = unidad
        self.categoria = categoria
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
