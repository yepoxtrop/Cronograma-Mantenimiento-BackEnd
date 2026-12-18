from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class CuentaCobroEstadoHistorico:
    Id: int | None = None
    IdCuentaCobro: int
    IdEstado: int
    FechaCambio: datetime
    IdPersonaResponsable: int | None = None
    Observacion: str | None = None
    IP: str | None = None
    CreadoEn: datetime
