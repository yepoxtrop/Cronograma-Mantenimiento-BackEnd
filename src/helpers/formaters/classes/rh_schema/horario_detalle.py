from dataclasses import dataclass
from datetime import datetime, time


@dataclass(kw_only=True)
class HorarioDetalle:
    Id: int | None = None
    IdHorario: int
    DiaSemana: int
    HoraEntrada: time
    HoraSalida: time
    BreakMinutos: int | None = None
    OrdenJornada: int
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
