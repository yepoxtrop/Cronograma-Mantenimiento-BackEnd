from dataclasses import dataclass


@dataclass(kw_only=True)
class TipoRelacionContractual:
    Id: int | None = None
    Nombre: str
