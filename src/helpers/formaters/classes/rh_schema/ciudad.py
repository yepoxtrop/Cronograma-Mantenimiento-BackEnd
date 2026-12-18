from dataclasses import dataclass


@dataclass(kw_only=True)
class Ciudad:
    Id: int | None = None
    NombreCiudad: str
    IdDepartamento: int
