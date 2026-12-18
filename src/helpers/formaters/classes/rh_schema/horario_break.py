from datetime import datetime, time
from ..schema_base import SchemaBase


class HorarioBreak(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdHorarioDetalle: int,
        NombreBreak: str,
        HoraInicio: time,
        HoraFin: time,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdHorarioDetalle = IdHorarioDetalle
        self.NombreBreak = NombreBreak
        self.HoraInicio = HoraInicio
        self.HoraFin = HoraFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
