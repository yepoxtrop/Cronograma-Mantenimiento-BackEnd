from ..schema_base import SchemaBase


class Ciudad(SchemaBase):
    def __init__(
        self,
        *,
        Id: int | None = None,
        NombreCiudad: str,
        IdDepartamento: int,
    ) -> None:
        self.Id = Id
        self.NombreCiudad = NombreCiudad
        self.IdDepartamento = IdDepartamento
        self._registrar()
