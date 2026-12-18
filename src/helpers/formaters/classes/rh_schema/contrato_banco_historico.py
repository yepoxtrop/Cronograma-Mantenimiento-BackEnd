from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ContratoBancoHistorico:
    Id: int | None = None
    IdContrato: int
    IdBanco: int
    NumeroCuenta: str
    TipoCuenta: str | None = None
    CuentaPrincipal: bool
    FechaInicio: date
    FechaFin: date | None = None
    EsActual: bool
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
