from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(kw_only=True)
class Arl:
    Id: int | None = None
    NombreARL: str
    NIT: str
    Telefono1: str | None = None
    Telefono2: str | None = None
    Correo: str | None = None
    Contacto: str | None = None
    PorcentajeRiesgo: Decimal
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
