from dataclasses import dataclass


@dataclass(kw_only=True)
class Departamento:
    Id: int | None = None
    NombreDepartamento: str
    IdPais: int
