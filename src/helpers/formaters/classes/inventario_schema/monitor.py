from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(kw_only=True)
class Monitor:
    activo_id: int
    frecuencia_hz: Decimal | None = None
    tamano_pulgadas: Decimal | None = None
    resolucion: str | None = None
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
