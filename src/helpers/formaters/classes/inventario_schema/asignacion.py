from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Asignacion:
    id: int | None = None
    codigo: str
    fecha_asignacion: datetime
    fecha_aceptacion: datetime | None = None
    acta: str | None = None
    empleado_id: int
    cedula_empleado: str
    tipo_asginacion_id: int
    tecnico_id: int | None = None
    estado: str
    observacion: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
