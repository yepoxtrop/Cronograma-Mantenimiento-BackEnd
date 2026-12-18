from datetime import date, datetime
from ..schema_base import SchemaBase


class PersonaEmpresaHistorico(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        IdEmpresa: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.IdEmpresa = IdEmpresa
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self._registrar()
