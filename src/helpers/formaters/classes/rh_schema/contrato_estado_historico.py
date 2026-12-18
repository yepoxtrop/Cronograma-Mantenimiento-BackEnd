from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class ContratoEstadoHistorico:
    Id: int | None = None
    IdContrato: int
    IdEstado: int
    FechaCambio: datetime
    IdPersonaResponsable: int | None = None
    Observacion: str | None = None
    OrigenCambio: str | None = None
    IP: str | None = None
    CreadoEn: datetime
