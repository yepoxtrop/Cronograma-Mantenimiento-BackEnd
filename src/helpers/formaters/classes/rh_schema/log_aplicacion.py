from datetime import datetime
from ..schema_base import SchemaBase


class LogAplicacion(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        Nivel: str,
        Modulo: str | None = None,
        Mensaje: str,
        Detalle: str | None = None,
        TraceId: str | None = None,
        IdPersona: int | None = None,
        UsuarioExterno: str | None = None,
        IP: str | None = None,
        FechaLog: datetime,
    ) -> None:
        self.Id = Id
        self.Nivel = Nivel
        self.Modulo = Modulo
        self.Mensaje = Mensaje
        self.Detalle = Detalle
        self.TraceId = TraceId
        self.IdPersona = IdPersona
        self.UsuarioExterno = UsuarioExterno
        self.IP = IP
        self.FechaLog = FechaLog
        self._registrar()
