from datetime import date, datetime
from ..schema_base import SchemaBase


class ContratoFondoCesantiaHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdFondoCesantia: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        EsActual: bool,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdFondoCesantia = IdFondoCesantia
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.EsActual = EsActual
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
