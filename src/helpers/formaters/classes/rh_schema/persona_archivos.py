from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class PersonaArchivos:
    Id: int | None = None
    IdPersona: int
    TipoArchivo: str
    NombreArchivo: str
    RutaArchivo: str
    FechaCarga: datetime
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
