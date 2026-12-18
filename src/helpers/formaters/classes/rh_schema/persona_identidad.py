from dataclasses import dataclass
from datetime import datetime


@dataclass(kw_only=True)
class PersonaIdentidad:
    Id: int | None = None
    IdPersona: int
    Proveedor: str
    IdentificadorExterno: str
    UsuarioDominio: str | None = None
    CorreoCorporativo: str | None = None
    UltimoLogin: datetime | None = None
    IdEstado: int
    CreadoEn: datetime
    ActualizadoEn: datetime | None = None
