from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Banco:
    Id: int | None = None
    Nombre: str
    NIT: str
    Telefono1: str | None = None
    Telefono2: str | None = None
    Correo: str | None = None
    Contacto: str | None = None
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
