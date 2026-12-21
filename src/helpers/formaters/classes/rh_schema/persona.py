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
        CreadoEn: datetime | None = None,
        CreadoPor: int | None = None,
        ActualizadoEn: datetime | None = None,
        ActualizadoPor: int | None = None,
        EliminadoEn: datetime | None = None,
        EliminadoPor: int | None = None,
        IpOrigen: str | None = None,
        AgenteUsuario: str | None = None,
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
        self.CreadoEn = CreadoEn if CreadoEn is not None else datetime.now()
        self.CreadoPor = CreadoPor
        self.ActualizadoEn = ActualizadoEn
        self.ActualizadoPor = ActualizadoPor
        self.EliminadoEn = EliminadoEn
        self.EliminadoPor = EliminadoPor
        self.IpOrigen = IpOrigen
        self.AgenteUsuario = AgenteUsuario
