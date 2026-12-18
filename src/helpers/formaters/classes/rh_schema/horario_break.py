from dataclasses import dataclass
from datetime import datetime, time


@dataclass(kw_only=True)
class HorarioBreak:
    Id: int | None = None
    IdHorarioDetalle: int
    NombreBreak: str
    HoraInicio: time
    HoraFin: time
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
