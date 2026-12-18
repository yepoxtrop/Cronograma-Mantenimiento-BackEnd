from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Switch:
    activo_id: int
    firmware: str | None = None
    gestionable: bool | None = None
    numero_puertos: int | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
