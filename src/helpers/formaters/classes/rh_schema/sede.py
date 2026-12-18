from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Sede:
    Id: int | None = None
    IdEmpresa: int
    NombreSede: str
    Direccion: str
    IdCiudad: int
    Telefono: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
