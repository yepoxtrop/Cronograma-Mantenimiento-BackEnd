from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class OtrosiArchivo:
    Id: int | None = None
    IdOtrosi: int
    TipoDocumento: str
    NombreArchivo: str
    RutaArchivo: str
    FechaCarga: datetime
    IdPersonaResponsable: int | None = None
    IdEstado: int
    ActualizadoEn: datetime | None = None
