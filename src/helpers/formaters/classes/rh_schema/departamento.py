from ..schema_base import SchemaBase


class Departamento(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreDepartamento: str,
        IdPais: int,
    ) -> None:
        self.Id = Id
        self.NombreDepartamento = NombreDepartamento
        self.IdPais = IdPais
        self._registrar()
