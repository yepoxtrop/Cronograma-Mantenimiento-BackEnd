from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class UsuarioApp:
    id: int | None = None
    empleado_ref_id: int | None = None
    usuario: str
    email: str | None = None
    rol: str
    activo: bool
    created_at: datetime
    created_by: int | None = None
    updated_at: datetime | None = None
    updated_by: int | None = None
    deleted_at: datetime | None = None
    deleted_by: int | None = None
    ip_origen: str | None = None
    user_agent: str | None = None
