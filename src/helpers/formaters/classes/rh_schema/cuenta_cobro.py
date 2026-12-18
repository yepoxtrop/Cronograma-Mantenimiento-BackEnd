from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(kw_only=True)
class CuentaCobro:
    Id: int | None = None
    IdContrato: int
    NumeroCuentaCobro: str
    PeriodoInicio: date
    PeriodoFin: date
    TipoCuentaCobro: str
    GeneradaPorEmpresa: bool
    FechaRadicacion: datetime
    FechaAprobacion: datetime | None = None
    FechaPago: datetime | None = None
    ValorBruto: Decimal
    Descuentos: Decimal | None = None
    ValorNeto: Decimal
    Observacion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
