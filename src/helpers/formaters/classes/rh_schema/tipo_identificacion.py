from dataclasses import dataclass


@dataclass(kw_only=True)
class TipoIdentificacion:
    Id: int | None = None
    Descripcion: str
    