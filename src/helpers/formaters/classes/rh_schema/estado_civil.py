from dataclasses import dataclass


@dataclass(kw_only=True)
class EstadoCivil:
    Id: int | None = None
    Descripcion: str
