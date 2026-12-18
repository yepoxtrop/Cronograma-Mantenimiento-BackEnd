from datetime import datetime
from ..schema_base import SchemaBase


class Fondo(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreFondo: str,
        NIT: str,
        TipoFondo: str | None = None,
        Telefono1: str | None = None,
        Telefono2: str | None = None,
        Correo: str | None = None,
        Contacto: str | None = None,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.NombreFondo = NombreFondo
        self.NIT = NIT
        self.TipoFondo = TipoFondo
        self.Telefono1 = Telefono1
        self.Telefono2 = Telefono2
        self.Correo = Correo
        self.Contacto = Contacto
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
