from datetime import date, datetime
from ..schema_base import SchemaBase


class ComposicionHw(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        activo_id: int,
        componente_id: int,
        cantidad: int,
        ubicacion: str | None = None,
        serial_componente: str | None = None,
        fecha_instalacion: date | None = None,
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
        self.activo_id = activo_id
        self.componente_id = componente_id
        self.cantidad = cantidad
        self.ubicacion = ubicacion
        self.serial_componente = serial_componente
        self.fecha_instalacion = fecha_instalacion
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
