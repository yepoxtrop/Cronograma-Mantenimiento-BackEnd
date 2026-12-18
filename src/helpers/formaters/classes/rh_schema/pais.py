from ..schema_base import SchemaBase


class Pais(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombrePais: str,
    ) -> None:
        self.Id = Id
        self.NombrePais = NombrePais
        self._registrar()
