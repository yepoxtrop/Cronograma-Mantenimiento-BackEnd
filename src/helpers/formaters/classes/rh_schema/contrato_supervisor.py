from datetime import date, datetime
from ..schema_base import SchemaBase


class ContratoSupervisor(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdSupervisor: int,
        TipoSupervisor: str | None = None,
        FechaInicio: date,
        FechaFin: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdSupervisor = IdSupervisor
        self.TipoSupervisor = TipoSupervisor
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
