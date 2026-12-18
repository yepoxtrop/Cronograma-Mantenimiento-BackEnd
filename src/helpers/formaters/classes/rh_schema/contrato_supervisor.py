from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ContratoSupervisor:
    Id: int | None = None
    IdContrato: int
    IdSupervisor: int
    TipoSupervisor: str | None = None
    FechaInicio: date
    FechaFin: date | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
