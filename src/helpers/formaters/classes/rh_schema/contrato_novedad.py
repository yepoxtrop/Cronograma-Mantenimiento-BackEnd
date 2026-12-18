from datetime import date, datetime
from decimal import Decimal
from ..schema_base import SchemaBase


class ContratoNovedad(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        IdTipoNovedad: int,
        FechaInicio: date,
        FechaFin: date | None = None,
        Cantidad: Decimal | None = None,
        Valor: Decimal | None = None,
        Observacion: str | None = None,
        IdEstado: int,
        IdPersonaResponsable: int | None = None,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.IdTipoNovedad = IdTipoNovedad
        self.FechaInicio = FechaInicio
        self.FechaFin = FechaFin
        self.Cantidad = Cantidad
        self.Valor = Valor
        self.Observacion = Observacion
        self.IdEstado = IdEstado
        self.IdPersonaResponsable = IdPersonaResponsable
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
