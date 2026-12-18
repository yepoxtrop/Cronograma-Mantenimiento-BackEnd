from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class CuentaCobroArchivo:
    Id: int | None = None
    IdCuentaCobro: int
    NombreArchivo: str
    RutaArchivo: str
    TipoArchivo: str | None = None
    FechaCarga: datetime
    IdPersonaResponsable: int | None = None
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
