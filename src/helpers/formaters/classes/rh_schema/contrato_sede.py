from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ContratoSede:
    Id: int | None = None
    IdContrato: int
    IdSede: int
    FechaInicio: date
    FechaFin: date | None = None
    EsActual: bool
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
