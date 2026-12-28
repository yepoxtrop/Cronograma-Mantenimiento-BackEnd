from datetime import datetime
from ..schema_base import SchemaBase


class DetallePuestoTrabajo(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        puesto_trabajo_id: int,
        activo_id: int,
        fecha_asignacion_puesto: datetime | None = None,
        fecha_devolucion_puesto: datetime | None = None,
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
        self.puesto_trabajo_id = puesto_trabajo_id
        self.activo_id = activo_id
        self.fecha_asignacion_puesto = fecha_asignacion_puesto
        self.fecha_devolucion_puesto = fecha_devolucion_puesto
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
