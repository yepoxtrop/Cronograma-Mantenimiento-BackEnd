from dataclasses import dataclass
from datetime import date, datetime


@dataclass(kw_only=True)
class Persona:
    Id: int | None = None
    IdTipoDocumento: int
    NumeroDocumento: str
    PrimerNombre: str
    SegundoNombre: str | None = None
    PrimerApellido: str
    SegundoApellido: str | None = None
    FechaNacimiento: date | None = None
    IdGenero: int
    IdEstadoCivil: int
    IdEstado: int
    CreadoEn: datetime = datetime.now()
    ActualizadoEn: datetime | None = None
