from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(kw_only=True)
class ContratoNovedad:
    Id: int | None = None
    IdContrato: int
    IdTipoNovedad: int
    FechaInicio: date
    FechaFin: date | None = None
    Cantidad: Decimal | None = None
    Valor: Decimal | None = None
    Observacion: str | None = None
    IdEstado: int
    IdPersonaResponsable: int | None = None
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
