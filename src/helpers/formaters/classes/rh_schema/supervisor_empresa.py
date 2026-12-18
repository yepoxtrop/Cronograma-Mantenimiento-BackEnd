from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class SupervisorEmpresa:
    Id: int | None = None
    IdSupervisor: int
    IdEmpresa: int
    FechaInicio: date
    FechaFin: date | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
