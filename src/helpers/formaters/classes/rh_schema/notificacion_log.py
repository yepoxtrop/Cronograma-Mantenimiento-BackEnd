from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class NotificacionLog:
    Id: int | None = None
    IdNotificacion: int
    Canal: str
    Resultado: str
    Detalle: str | None = None
    FechaIntento: datetime
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
