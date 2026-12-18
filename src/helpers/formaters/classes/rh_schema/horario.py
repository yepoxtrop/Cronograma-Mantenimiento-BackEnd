from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class Horario:
    Id: int | None = None
    IdEmpresa: int
    NombreHorario: str
    Descripcion: str | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
