from datetime import date, datetime
from ..schema_base import SchemaBase


class Contrato(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        IdEmpresa: int,
        IdPlantillaVersion: int,
        IdCargo: int,
        IdHorario: int | None = None,
        NumeroContrato: str,
        FechaInicio: date,
        FechaFin: date | None = None,
        FechaFirma: date | None = None,
        Observacion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.IdEmpresa = IdEmpresa
        self.IdPlantillaVersion = IdPlantillaVersion
        self.IdCargo = IdCargo
        self.IdHorario = IdHorario
        self.NumeroContrato = NumeroContrato
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.FechaFirma = FechaFirma
        self.Observacion = Observacion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
