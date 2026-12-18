from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ComposicionSw:
    id: int | None = None
    activo_id: int
    software_id: int
    version_instalada: str | None = None
    licencia: str | None = None
    ruta_instalador: str | None = None
    fecha_instalacion: date | None = None
    observacion: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
