from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class AuditoriaEvento:
    Id: int | None = None
    Modulo: str
    Entidad: str
    RegistroId: str
    TipoAccion: str
    IdPersonaResponsable: int | None = None
    UsuarioExterno: str | None = None
    IP: str | None = None
    UserAgent: str | None = None
    FechaEvento: datetime
    Observacion: str | None = None
