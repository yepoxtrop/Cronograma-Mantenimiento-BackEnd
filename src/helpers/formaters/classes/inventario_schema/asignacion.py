from datetime import datetime
from ..schema_base import SchemaBase


class Asignacion(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        codigo: str,
        fecha_asignacion: datetime | None, 
        fecha_entrega: datetime | None = None, # Cuando se firma el acta
        fecha_aceptacion: datetime | None = None,
        acta: str | None = None,
        empleado_id: int,
        tecnico_id: int,
        sede_id: int,
        estado_asignacion_id: int,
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
        self.codigo = codigo
        self.fecha_asignacion = fecha_asignacion
        self.fecha_entrega = fecha_entrega
        self.fecha_aceptacion = fecha_aceptacion
        self.acta = acta
        self.empleado_id = empleado_id
        self.sede_id = sede_id
        self.tecnico_id = tecnico_id
        self.estado_asignacion_id = estado_asignacion_id
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
