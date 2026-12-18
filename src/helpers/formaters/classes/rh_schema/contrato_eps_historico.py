from datetime import date, datetime
from ..schema_base import SchemaBase


class ContratoEpsHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdEPS: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        EsActual: bool,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdEPS = IdEPS
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.EsActual = EsActual
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
