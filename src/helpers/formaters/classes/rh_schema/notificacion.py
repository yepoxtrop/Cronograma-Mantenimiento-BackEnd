from datetime import datetime
from ..schema_base import SchemaBase


class Notificacion(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        Titulo: str,
        Mensaje: str,
        TipoNotificacion: str,
        Leida: bool,
        FechaEnvio: datetime,
        FechaLectura: datetime | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.Titulo = Titulo
        self.Mensaje = Mensaje
        self.TipoNotificacion = TipoNotificacion
        self.Leida = Leida
        self.FechaEnvio = FechaEnvio
        self.FechaLectura = FechaLectura
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
