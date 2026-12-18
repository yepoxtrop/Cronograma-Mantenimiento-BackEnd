from dataclasses import dataclass


@dataclass(kw_only=True)
class TipoNovedad:
    Id: int | None = None
    NombreTipoNovedad: str
    Descripcion: str | None = None
    AfectaPago: bool
    RequiereSoporte: bool
    IdEstado: int
