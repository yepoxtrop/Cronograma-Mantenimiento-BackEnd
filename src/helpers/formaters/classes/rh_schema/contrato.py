from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class Contrato:
    Id: int | None = None
    IdPersona: int
    IdEmpresa: int
    IdPlantillaVersion: int
    IdCargo: int
    IdHorario: int | None = None
    NumeroContrato: str
    FechaInicio: date
    FechaFin: date | None = None
    FechaFirma: date | None = None
    Observacion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
