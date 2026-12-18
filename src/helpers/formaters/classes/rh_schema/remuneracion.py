from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(kw_only=True)
class Remuneracion:
    Id: int | None = None
    IdContrato: int
    IdConcepto: int
    Valor: Decimal
    FechaInicio: date
    FechaFin: date | None = None
    EsActual: bool
    Observacion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
