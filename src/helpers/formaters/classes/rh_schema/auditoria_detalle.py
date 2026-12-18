from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class AuditoriaDetalle:
    Id: int | None = None
    IdEvento: int
    Campo: str
    ValorAnterior: str | None = None
    ValorNuevo: str | None = None
    TipoDato: str | None = None
    CreadoEn: datetime
