from dataclasses import dataclass


@dataclass(kw_only=True)
class Genero:
    Id: int | None = None
    Descripcion: str
