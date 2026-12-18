from datetime import datetime, time
from ..schema_base import SchemaBase


class HorarioDetalle(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdHorario: int,
        DiaSemana: int,
        HoraEntrada: time,
        HoraSalida: time,
        BreakMinutos: int | None = None,
        OrdenJornada: int,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdHorario = IdHorario
        self.DiaSemana = DiaSemana
        self.HoraEntrada = HoraEntrada
        self.HoraSalida = HoraSalida
        self.BreakMinutos = BreakMinutos
        self.OrdenJornada = OrdenJornada
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
