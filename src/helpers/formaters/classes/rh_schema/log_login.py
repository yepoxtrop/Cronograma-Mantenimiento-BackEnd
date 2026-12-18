from datetime import datetime
from ..schema_base import SchemaBase


class LogLogin(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int | None = None,
        UsuarioExterno: str | None = None,
        Proveedor: str,
        FechaLogin: datetime,
        Exitoso: bool,
        IP: str | None = None,
        UserAgent: str | None = None,
        Mensaje: str | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.UsuarioExterno = UsuarioExterno
        self.Proveedor = Proveedor
        self.FechaLogin = FechaLogin
        self.Exitoso = Exitoso
        self.IP = IP
        self.UserAgent = UserAgent
        self.Mensaje = Mensaje
        self._registrar()
