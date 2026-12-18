from datetime import datetime
from ..schema_base import SchemaBase


class PersonaArchivos(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        TipoArchivo: str,
        NombreArchivo: str,
        RutaArchivo: str,
        FechaCarga: datetime,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.TipoArchivo = TipoArchivo
        self.NombreArchivo = NombreArchivo
        self.RutaArchivo = RutaArchivo
        self.FechaCarga = FechaCarga
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
