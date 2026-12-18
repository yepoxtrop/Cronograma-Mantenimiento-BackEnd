from ..schema_base import SchemaBase


class TipoRelacionContractual(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        Nombre: str,
    ) -> None:
        self.Id = Id
        self.Nombre = Nombre
        self._registrar()
