from ..schema_base import SchemaBase


class TipoIdentificacion(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        Descripcion: str,
    ) -> None:
        self.Id = Id
        self.Descripcion = Descripcion
        self._registrar()
