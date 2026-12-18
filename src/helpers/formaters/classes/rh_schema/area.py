from datetime import datetime
from ..schema_base import SchemaBase


class Area(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdEmpresa: int,
        NombreArea: str,
        Descripcion: str,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdEmpresa = IdEmpresa
        self.NombreArea = NombreArea
        self.Descripcion = Descripcion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
