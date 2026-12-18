from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Area:
    Id: int | None = None
    IdEmpresa: int
    NombreArea: str
    Descripcion: str
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
