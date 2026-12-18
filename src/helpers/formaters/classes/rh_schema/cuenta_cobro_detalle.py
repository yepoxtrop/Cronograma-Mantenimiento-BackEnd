from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(kw_only=True)
class CuentaCobroDetalle:
    Id: int | None = None
    IdCuentaCobro: int
    Concepto: str
    Cantidad: Decimal
    ValorUnitario: Decimal
    ValorTotal: Decimal
    Observacion: str | None = None
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
