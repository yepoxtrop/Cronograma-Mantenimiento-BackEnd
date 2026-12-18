from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Empresa:
    Id: int | None = None
    RazonSocial: str
    NIT: str
    IdCiudad: int
    Direccion: str
    Telefono: str
    PeriodoPago: str
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
