from datetime import date, datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class CuentaCobro(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        NumeroCuentaCobro: str,
        PeriodoInicio: date,
        PeriodoFin: date,
        TipoCuentaCobro: str,
        GeneradaPorEmpresa: bool,
        FechaRadicacion: datetime,
        FechaAprobacion: datetime | None = None,
        FechaPago: datetime | None = None,
        ValorBruto: Decimal,
        Descuentos: Decimal | None = None,
        ValorNeto: Decimal,
        Observacion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.NumeroCuentaCobro = NumeroCuentaCobro
        self.PeriodoInicio = PeriodoInicio
        self.PeriodoFin = PeriodoFin
        self.TipoCuentaCobro = TipoCuentaCobro
        self.GeneradaPorEmpresa = GeneradaPorEmpresa
        self.FechaRadicacion = FechaRadicacion
        self.FechaAprobacion = FechaAprobacion
        self.FechaPago = FechaPago
        self.ValorBruto = ValorBruto
        self.Descuentos = Descuentos
        self.ValorNeto = ValorNeto
        self.Observacion = Observacion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
