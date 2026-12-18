from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class LogAplicacion:
    Id: int | None = None
    Nivel: str
    Modulo: str | None = None
    Mensaje: str
    Detalle: str | None = None
    TraceId: str | None = None
    IdPersona: int | None = None
    UsuarioExterno: str | None = None
    IP: str | None = None
    FechaLog: datetime
