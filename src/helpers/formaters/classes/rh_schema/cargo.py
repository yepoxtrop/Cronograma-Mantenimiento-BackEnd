from datetime import datetime
from ..schema_base import SchemaBase


class Cargo(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdArea: int,
        NombreCargo: str,
        DetalleCargo: str | None = None,
        TieneHorasExtras: bool,
        IdHorario: int,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdArea = IdArea
        self.NombreCargo = NombreCargo
        self.DetalleCargo = DetalleCargo
        self.TieneHorasExtras = TieneHorasExtras
        self.IdHorario = IdHorario
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
