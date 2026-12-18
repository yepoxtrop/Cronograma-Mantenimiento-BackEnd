from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Notificacion:
    Id: int | None = None
    IdPersona: int
    Titulo: str
    Mensaje: str
    TipoNotificacion: str
    Leida: bool
    FechaEnvio: datetime
    FechaLectura: datetime | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
