from datetime import datetime
from ..schema_base import SchemaBase


class PersonaContacto(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        CorreoPersonal: str | None = None,
        TelefonoFijo: str | None = None,
        Celular: str,
        Direccion: str,
        IdCiudad: int,
        CodigoPostal: str | None = None,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.CorreoPersonal = CorreoPersonal
        self.TelefonoFijo = TelefonoFijo
        self.Celular = Celular
        self.Direccion = Direccion
        self.IdCiudad = IdCiudad
        self.CodigoPostal = CodigoPostal
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
