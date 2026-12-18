from datetime import date, datetime
from ..schema_base import SchemaBase


class PersonaContratoHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        IdContrato: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.IdContrato = IdContrato
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self._registrar()
