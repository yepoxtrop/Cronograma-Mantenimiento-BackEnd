from datetime import date, datetime
from ..schema_base import SchemaBase


class ContratoPlantillaVersion(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPlantilla: int,
        Version: int,
        TextoContrato: str | None = None,
        DuracionBase: str | None = None,
        TienePrestaciones: bool,
        RequiereCuentaCobro: bool,
        ActivaDesde: date,
        ActivaHasta: date | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPlantilla = IdPlantilla
        self.Version = Version
        self.TextoContrato = TextoContrato
        self.DuracionBase = DuracionBase
        self.TienePrestaciones = TienePrestaciones
        self.RequiereCuentaCobro = RequiereCuentaCobro
        self.ActivaDesde = ActivaDesde
        self.ActivaHasta = ActivaHasta
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
