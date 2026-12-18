from ..schema_base import SchemaBase


class TipoNovedad(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreTipoNovedad: str,
        Descripcion: str | None = None,
        AfectaPago: bool,
        RequiereSoporte: bool,
        IdEstado: int,
    ) -> None:
        self.Id = Id
        self.NombreTipoNovedad = NombreTipoNovedad
        self.Descripcion = Descripcion
        self.AfectaPago = AfectaPago
        self.RequiereSoporte = RequiereSoporte
        self.IdEstado = IdEstado
        self._registrar()
