from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class PersonaEmergencia:
    Id: int | None = None
    IdPersona: int
    NombreContacto: str
    Parentesco: str
    Telefono: str
    Direccion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
