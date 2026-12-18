from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class PersonaContratoHistorico:
    Id: int | None = None
    IdPersona: int
    IdContrato: int
    FechaInicio: date
    FechaFin: date | None = None
    IdEstado: int
    CreadoEn: datetime
