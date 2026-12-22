from datetime import datetime
from ..schema_base import SchemaBase


class Mantenimiento(SchemaBase):
    def __init__(
        self,
        *,
        id: int | None = None,
        fecha_programacion: datetime | None = None,
        fecha_realizacion: datetime | None = None,
        es_programado: bool,
        activo_id: int,
        tecnico_asignador_id: int | None = None,
        tecnico_responsable_id: int | None = None,
        tipo_mantenimiento_id: int,
        estado_man_id: int,
        tiene_caso: bool,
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
        self.fecha_programacion = fecha_programacion
        self.fecha_realizacion = fecha_realizacion
        self.es_programado = es_programado
        self.activo_id = activo_id
        self.tecnico_asignador_id = tecnico_asignador_id
        self.tecnico_responsable_id = tecnico_responsable_id
        self.tipo_mantenimiento_id = tipo_mantenimiento_id
        self.estado_man_id = estado_man_id
        self.tiene_caso = tiene_caso
        self.observacion = observacion
        self.CreadoEn = CreadoEn
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
