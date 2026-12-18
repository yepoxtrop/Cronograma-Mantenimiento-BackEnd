from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Componente:
    id: int | None = None
    tipo_componente_id: int
    nombre: str
    marca_id: int | None = None
    modelo: str | None = None
    velocidad_id: int | None = None
    capacidad_id: int | None = None
    observacion: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
