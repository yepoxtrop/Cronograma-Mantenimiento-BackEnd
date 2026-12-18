from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class ContratoNovedadArchivo:
    Id: int | None = None
    IdContratoNovedad: int
    TipoDocumento: str
    NombreArchivo: str
    RutaArchivo: str
    VersionArchivo: int
    FechaCarga: datetime
    IdPersonaResponsable: int | None = None
    IdEstado: int
