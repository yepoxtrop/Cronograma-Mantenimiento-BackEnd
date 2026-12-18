from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Computador:
    activo_id: int
    direccion_ip: str | None = None
    desktop_name: str | None = None
    es_dominio: bool | None = None
    sistema_operativo: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
