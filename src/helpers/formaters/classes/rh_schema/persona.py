from datetime import date, datetime
from ..schema_base import SchemaBase


class Persona(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        IdTipoDocumento: int,
        NumeroDocumento: str,
        PrimerNombre: str,
        SegundoNombre: str | None = None,
        PrimerApellido: str,
        SegundoApellido: str | None = None,
        FechaNacimiento: date | None = None,
        IdGenero: int,
        IdEstadoCivil: int,
        IdEstado: int,
        CreadoEn: datetime = datetime.now(),
        ActualizadoEn: datetime | None = None,
    ) -> None:
        self.Id = Id
        self.IdTipoDocumento = IdTipoDocumento
        self.NumeroDocumento = NumeroDocumento
        self.PrimerNombre = PrimerNombre
        self.SegundoNombre = SegundoNombre
        self.PrimerApellido = PrimerApellido
        self.SegundoApellido = SegundoApellido
        self.FechaNacimiento = FechaNacimiento
        self.IdGenero = IdGenero
        self.IdEstadoCivil = IdEstadoCivil
        self.IdEstado = IdEstado
        self.CreadoEn = CreadoEn
        self.ActualizadoEn = ActualizadoEn
        self._registrar()
