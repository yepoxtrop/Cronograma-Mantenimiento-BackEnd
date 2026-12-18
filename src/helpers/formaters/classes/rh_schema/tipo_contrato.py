from dataclasses import dataclass


@dataclass(kw_only=True)
class TipoContrato:
    Id: int | None = None
    Nombre: str
