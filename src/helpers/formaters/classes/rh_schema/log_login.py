from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class LogLogin:
    Id: int | None = None
    IdPersona: int | None = None
    UsuarioExterno: str | None = None
    Proveedor: str
    FechaLogin: datetime
    Exitoso: bool
    IP: str | None = None
    UserAgent: str | None = None
    Mensaje: str | None = None
