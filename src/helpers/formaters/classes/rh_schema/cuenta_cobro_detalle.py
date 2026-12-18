from datetime import datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class CuentaCobroDetalle(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdCuentaCobro: int,
        Concepto: str,
        Cantidad: Decimal,
        ValorUnitario: Decimal,
        ValorTotal: Decimal,
        Observacion: str | None = None,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdCuentaCobro = IdCuentaCobro
        self.Concepto = Concepto
        self.Cantidad = Cantidad
        self.ValorUnitario = ValorUnitario
        self.ValorTotal = ValorTotal
        self.Observacion = Observacion
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
