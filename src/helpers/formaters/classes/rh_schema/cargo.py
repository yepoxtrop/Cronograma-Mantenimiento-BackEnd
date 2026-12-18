from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Cargo:
    Id: int | None = None
    IdArea: int
    NombreCargo: str
    DetalleCargo: str | None = None
    TieneHorasExtras: bool
    IdHorario: int
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
