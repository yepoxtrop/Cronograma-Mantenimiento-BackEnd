from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class PersonaContacto:
    Id: int | None = None
    IdPersona: int
    CorreoPersonal: str | None = None
    TelefonoFijo: str | None = None
    Celular: str
    Direccion: str
    IdCiudad: int
    CodigoPostal: str | None = None
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
