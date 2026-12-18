from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class ContratoPlantillaVersion:
    Id: int | None = None
    IdPlantilla: int
    Version: int
    TextoContrato: str | None = None
    DuracionBase: str | None = None
    TienePrestaciones: bool
    RequiereCuentaCobro: bool
    ActivaDesde: date
    ActivaHasta: date | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
