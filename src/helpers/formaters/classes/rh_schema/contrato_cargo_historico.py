from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ContratoCargoHistorico:
    Id: int | None = None
    IdContrato: int
    IdCargo: int
    FechaInicio: date
    FechaFin: date | None = None
    EsActual: bool
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
