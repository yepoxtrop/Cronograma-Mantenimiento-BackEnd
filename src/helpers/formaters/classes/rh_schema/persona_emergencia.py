from datetime import datetime
from ..schema_base import SchemaBase


class PersonaEmergencia(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        NombreContacto: str,
        Parentesco: str,
        Telefono: str,
        Direccion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.NombreContacto = NombreContacto
        self.Parentesco = Parentesco
        self.Telefono = Telefono
        self.Direccion = Direccion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
