from datetime import datetime
from ..schema_base import SchemaBase


class AuditoriaDetalle(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdEvento: int,
        Campo: str,
        ValorAnterior: str | None = None,
        ValorNuevo: str | None = None,
        TipoDato: str | None = None,
        CreadoEn: datetime,
    ) -> None:
        self.Id = Id
        self.IdEvento = IdEvento
        self.Campo = Campo
        self.ValorAnterior = ValorAnterior
        self.ValorNuevo = ValorNuevo
        self.TipoDato = TipoDato
        self.CreadoEn = CreadoEn
        self._registrar()
