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
        created_at: datetime,
        created_by: int | None = None,
        updated_at: datetime | None = None,
        updated_by: int | None = None,
        deleted_at: datetime | None = None,
        deleted_by: int | None = None,
        ip_origen: str | None = None,
        user_agent: str | None = None,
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
        self.created_at = created_at
        self.created_by = created_by
        self.updated_at = updated_at
        self.updated_by = updated_by
        self.deleted_at = deleted_at
        self.deleted_by = deleted_by
        self.ip_origen = ip_origen
        self.user_agent = user_agent
        self._registrar()
