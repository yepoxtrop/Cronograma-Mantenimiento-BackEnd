from datetime import date, datetime
from ..schema_base import SchemaBase


class AreaSupervisor(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdArea: int,
        IdSupervisor: int,
        TipoSupervisor: str | None = None,
        FechaInicio: date,
        FechaFin: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdArea = IdArea
        self.IdSupervisor = IdSupervisor
        self.TipoSupervisor = TipoSupervisor
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
