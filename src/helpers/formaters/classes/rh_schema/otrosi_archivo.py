from datetime import datetime
from ..schema_base import SchemaBase


class OtrosiArchivo(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdOtrosi: int,
        TipoDocumento: str,
        NombreArchivo: str,
        RutaArchivo: str,
        FechaCarga: datetime,
        IdPersonaResponsable: int | None = None,
        IdEstado: int,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdOtrosi = IdOtrosi
        self.TipoDocumento = TipoDocumento
        self.NombreArchivo = NombreArchivo
        self.RutaArchivo = RutaArchivo
        self.FechaCarga = FechaCarga
        self.IdPersonaResponsable = IdPersonaResponsable
        self.IdEstado = IdEstado
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
