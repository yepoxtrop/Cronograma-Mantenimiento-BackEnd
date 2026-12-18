from datetime import datetime
from ..schema_base import SchemaBase


class Horario(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdEmpresa: int,
        NombreHorario: str,
        Descripcion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdEmpresa = IdEmpresa
        self.NombreHorario = NombreHorario
        self.Descripcion = Descripcion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
