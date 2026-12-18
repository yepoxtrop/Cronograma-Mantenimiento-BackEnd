from dataclasses import dataclass


@dataclass(kw_only=True)
class Estado:
    Id: int | None = None
    TipoEstado: str
    Descripcion: str
