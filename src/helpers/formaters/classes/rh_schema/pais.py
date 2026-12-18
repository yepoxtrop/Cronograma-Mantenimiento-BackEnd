from dataclasses import dataclass


@dataclass(kw_only=True)
class Pais:
    Id: int | None = None
    NombrePais: str
