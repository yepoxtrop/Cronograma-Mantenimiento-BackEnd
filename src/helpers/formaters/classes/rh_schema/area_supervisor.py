from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class AreaSupervisor:
    Id: int | None = None
    IdArea: int
    IdSupervisor: int
    TipoSupervisor: str | None = None
    FechaInicio: date
    FechaFin: date | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
