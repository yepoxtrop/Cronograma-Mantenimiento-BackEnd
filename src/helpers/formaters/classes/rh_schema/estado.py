from ..schema_base import SchemaBase


class Estado(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        TipoEstado: str,
        Descripcion: str,
    ) -> None:
        self.Id = Id
        self.TipoEstado = TipoEstado
        self.Descripcion = Descripcion
        self._registrar()
