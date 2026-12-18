from datetime import date, datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class Remuneracion(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdConcepto: int,
        Valor: Decimal,
        FechaInicio: date,
        FechaFin: date | None = None,
        EsActual: bool,
        Observacion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdConcepto = IdConcepto
        self.Valor = Valor
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.EsActual = EsActual
        self.Observacion = Observacion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
