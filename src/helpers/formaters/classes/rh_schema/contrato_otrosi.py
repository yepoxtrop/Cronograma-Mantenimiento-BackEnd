from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass(kw_only=True)
class ContratoOtrosi:
    Id: int | None = None
    IdContrato: int
    NumeroOtrosi: str
    TipoOtrosi: str | None = None
    Descripcion: str | None = None
    FechaFirma: date
    FechaInicioNueva: date | None = None
    FechaFinNueva: date | None = None
    ValorAnterior: Decimal | None = None
    NuevoValor: Decimal | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
