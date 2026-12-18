from datetime import datetime
from ..schema_base import SchemaBase


class ParametroSistema(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        Codigo: str,
        NombreParametro: str,
        Valor: str,
        TipoDato: str,
        Descripcion: str | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.Codigo = Codigo
        self.NombreParametro = NombreParametro
        self.Valor = Valor
        self.TipoDato = TipoDato
        self.Descripcion = Descripcion
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
