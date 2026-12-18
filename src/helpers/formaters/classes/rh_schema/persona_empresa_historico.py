from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class PersonaEmpresaHistorico:
    Id: int | None = None
    IdPersona: int
    IdEmpresa: int
    FechaInicio: date
    FechaFin: date | None = None
    IdEstado: int
    CreadoEn: datetime
