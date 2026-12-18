from datetime import datetime
from ..schema_base import SchemaBase


class ContratoArchivo(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdContrato: int,
        TipoDocumento: str,
        NombreArchivo: str,
        RutaArchivo: str,
        VersionArchivo: int,
        FechaCarga: datetime,
        IdPersonaResponsable: int | None = None,
        IdEstado: int,
    ) -> None:
        self.Id = Id
        self.IdContrato = IdContrato
        self.TipoDocumento = TipoDocumento
        self.NombreArchivo = NombreArchivo
        self.RutaArchivo = RutaArchivo
        self.VersionArchivo = VersionArchivo
        self.FechaCarga = FechaCarga
        self.IdPersonaResponsable = IdPersonaResponsable
        self.IdEstado = IdEstado
        self._registrar()
