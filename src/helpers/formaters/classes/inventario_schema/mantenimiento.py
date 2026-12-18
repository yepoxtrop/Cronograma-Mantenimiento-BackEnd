from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Mantenimiento:
    id: int | None = None
    fecha_programacion: datetime | None = None
    fecha_realizacion: datetime | None = None
    es_programado: bool
    activo_id: int
    tecnico_asignador_id: int | None = None
    tecnico_responsable_id: int | None = None
    tipo_mantenimiento_id: int
    estado_man_id: int
    tiene_caso: bool
    observacion: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
