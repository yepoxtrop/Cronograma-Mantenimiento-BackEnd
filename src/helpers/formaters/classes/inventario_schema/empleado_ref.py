from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class EmpleadoRef:
    id: int | None = None
    id_persona_externa: int
    numero_documento: str
    nombre_completo: str
    area: str | None = None
    cargo: str | None = None
    sede: str | None = None
    activo: bool
    sincronizado_en: datetime | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
