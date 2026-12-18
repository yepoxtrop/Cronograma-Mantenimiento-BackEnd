from datetime import datetime
from ..schema_base import SchemaBase


class AuditoriaEvento(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        Modulo: str,
        Entidad: str,
        RegistroId: str,
        TipoAccion: str,
        IdPersonaResponsable: int | None = None,
        UsuarioExterno: str | None = None,
        IP: str | None = None,
        UserAgent: str | None = None,
        FechaEvento: datetime,
        Observacion: str | None = None,
    ) -> None:
        self.Id = Id
        self.Modulo = Modulo
        self.Entidad = Entidad
        self.RegistroId = RegistroId
        self.TipoAccion = TipoAccion
        self.IdPersonaResponsable = IdPersonaResponsable
        self.UsuarioExterno = UsuarioExterno
        self.IP = IP
        self.UserAgent = UserAgent
        self.FechaEvento = FechaEvento
        self.Observacion = Observacion
        self._registrar()
