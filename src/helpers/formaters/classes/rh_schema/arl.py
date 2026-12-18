from datetime import datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class Arl(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreARL: str,
        NIT: str,
        Telefono1: str | None = None,
        Telefono2: str | None = None,
        Correo: str | None = None,
        Contacto: str | None = None,
        PorcentajeRiesgo: Decimal,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.NombreARL = NombreARL
        self.NIT = NIT
        self.Telefono1 = Telefono1
        self.Telefono2 = Telefono2
        self.Correo = Correo
        self.Contacto = Contacto
        self.PorcentajeRiesgo = PorcentajeRiesgo
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
