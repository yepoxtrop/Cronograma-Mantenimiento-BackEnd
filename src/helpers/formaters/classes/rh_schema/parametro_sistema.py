from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class ParametroSistema:
    Id: int | None = None
    Codigo: str
    NombreParametro: str
    Valor: str
    TipoDato: str
    Descripcion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
