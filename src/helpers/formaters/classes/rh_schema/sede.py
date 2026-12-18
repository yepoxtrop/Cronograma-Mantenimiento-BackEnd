from datetime import datetime
from ..schema_base import SchemaBase


class Sede(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdEmpresa: int,
        NombreSede: str,
        Direccion: str,
        IdCiudad: int,
        Telefono: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdEmpresa = IdEmpresa
        self.NombreSede = NombreSede
        self.Direccion = Direccion
        self.IdCiudad = IdCiudad
        self.Telefono = Telefono
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
