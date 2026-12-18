from datetime import date, datetime
from ..schema_base import SchemaBase


class SupervisorEmpresa(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdSupervisor: int,
        IdEmpresa: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdSupervisor = IdSupervisor
        self.IdEmpresa = IdEmpresa
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
