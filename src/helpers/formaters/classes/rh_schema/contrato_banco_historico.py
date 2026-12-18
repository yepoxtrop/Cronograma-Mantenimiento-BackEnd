from datetime import date, datetime
from ..schema_base import SchemaBase


class ContratoBancoHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdBanco: int,
        NumeroCuenta: str,
        TipoCuenta: str | None = None,
        CuentaPrincipal: bool,
        FechaInicio: date,
        FechaFin: date | None = None,
        EsActual: bool,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdBanco = IdBanco
        self.NumeroCuenta = NumeroCuenta
        self.TipoCuenta = TipoCuenta
        self.CuentaPrincipal = CuentaPrincipal
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.EsActual = EsActual
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
