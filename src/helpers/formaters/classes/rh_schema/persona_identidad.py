from datetime import datetime
from ..schema_base import SchemaBase


class PersonaIdentidad(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdPersona: int,
        Proveedor: str,
        IdentificadorExterno: str,
        UsuarioDominio: str | None = None,
        CorreoCorporativo: str | None = None,
        UltimoLogin: datetime | None = None,
        IdEstado: int,
        CreadoEn: datetime,
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdPersona = IdPersona
        self.Proveedor = Proveedor
        self.IdentificadorExterno = IdentificadorExterno
        self.UsuarioDominio = UsuarioDominio
        self.CorreoCorporativo = CorreoCorporativo
        self.UltimoLogin = UltimoLogin
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
