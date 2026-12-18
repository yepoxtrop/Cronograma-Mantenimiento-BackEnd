from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class ContratoArchivo:
    Id: int | None = None
    IdContrato: int
    TipoDocumento: str
    NombreArchivo: str
    RutaArchivo: str
    VersionArchivo: int
    FechaCarga: datetime
    IdPersonaResponsable: int | None = None
    IdEstado: int
