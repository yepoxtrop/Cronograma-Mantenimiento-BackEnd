from datetime import datetime
from ..schema_base import SchemaBase


class CuentaCobroArchivo(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdCuentaCobro: int,
        NombreArchivo: str,
        RutaArchivo: str,
        TipoArchivo: str | None = None,
        FechaCarga: datetime,
        IdPersonaResponsable: int | None = None,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdCuentaCobro = IdCuentaCobro
        self.NombreArchivo = NombreArchivo
        self.RutaArchivo = RutaArchivo
        self.TipoArchivo = TipoArchivo
        self.FechaCarga = FechaCarga
        self.IdPersonaResponsable = IdPersonaResponsable
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
