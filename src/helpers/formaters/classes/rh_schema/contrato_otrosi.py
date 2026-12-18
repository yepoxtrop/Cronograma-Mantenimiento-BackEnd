from datetime import date, datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class ContratoOtrosi(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        NumeroOtrosi: str,
        TipoOtrosi: str | None = None,
        Descripcion: str | None = None,
        FechaFirma: date,
        FechaInicioNueva: date | None = None,
        FechaFinNueva: date | None = None,
        ValorAnterior: Decimal | None = None,
        NuevoValor: Decimal | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.NumeroOtrosi = NumeroOtrosi
        self.TipoOtrosi = TipoOtrosi
        self.Descripcion = Descripcion
        self.FechaFirma = FechaFirma
        self.FechaInicioNueva = FechaInicioNueva
        self.FechaFinNueva = FechaFinNueva
        self.ValorAnterior = ValorAnterior
        self.NuevoValor = NuevoValor
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
