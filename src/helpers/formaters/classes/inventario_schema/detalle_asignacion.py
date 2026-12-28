from datetime import datetime
from ..schema_base import SchemaBase


class DetalleAsignacion(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        activo_id: int,
        asignacion_id: int,
        observacion: str | None = None,
        estado: bool = True,
        fecha_devolucion: datetime | None = None,
        observacion_devolucion: str | None = None, 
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
        self.asignacion_id = asignacion_id
        self.observacion = observacion
        self.estado = estado
        self.fecha_devolucion = fecha_devolucion
        self.observacion_devolucion = observacion_devolucion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
